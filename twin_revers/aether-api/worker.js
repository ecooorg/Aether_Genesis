const OWNER="ecooorg", REPO="Aether_Reverse", WORKFLOW="aether_pulse.yml";
const COOKIE="aether_session", STATE_COOKIE="aether_oauth_state";
const json=(data,status=200,headers={})=>new Response(JSON.stringify(data),{status,headers:{"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store",...headers}});
const b64url=bytes=>btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");
const fromB64url=value=>Uint8Array.from(atob(value.replace(/-/g,"+").replace(/_/g,"/")+"===".slice((value.length+3)%4)),c=>c.charCodeAt(0));
const cookie=(request,name)=>((request.headers.get("Cookie")||"").split(";").map(x=>x.trim()).find(x=>x.startsWith(name+"="))||"").slice(name.length+1);
const secureCookie=(name,value,maxAge)=>`${name}=${value}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${maxAge}`;
async function cryptoKey(secret){
 const raw=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(secret));
 return crypto.subtle.importKey("raw",raw,{name:"AES-GCM"},false,["encrypt","decrypt"]);
}
async function seal(value,secret){
 const iv=crypto.getRandomValues(new Uint8Array(12)),key=await cryptoKey(secret);
 const encrypted=await crypto.subtle.encrypt({name:"AES-GCM",iv},key,new TextEncoder().encode(JSON.stringify(value)));
 return b64url(new Uint8Array([...iv,...new Uint8Array(encrypted)]));
}
// GitHub rejects a workflow_dispatch payload above 65535 characters, so the conversation context is fitted to the
// real sealed size (UTF-8 bytes plus IV and tag, Base64 expanded) instead of a fixed message count.
const MAX_SEALED_CHARS=60000;
function fitContext(text,items,limit=MAX_SEALED_CHARS){
 const encoder=new TextEncoder(),size=context=>Math.ceil((encoder.encode(JSON.stringify({message:text,conversation_context:context})).length+28)*4/3);
 const context=items.slice(-10).map(item=>({role:item.role,content:String(item.content??"")}));
 while(context.length&&size(context)>limit){
  if(context.length>1){context.shift();continue}
  const keep=Math.floor(context[0].content.length*0.8);
  if(keep<1){context.length=0;break}
  context[0]={...context[0],content:context[0].content.slice(0,keep)};
 }
 return context;
}
async function unseal(value,secret){
 try{
  const bytes=fromB64url(value),iv=bytes.slice(0,12),data=bytes.slice(12),key=await cryptoKey(secret);
  const clear=await crypto.subtle.decrypt({name:"AES-GCM",iv},key,data);
  const session=JSON.parse(new TextDecoder().decode(clear));
  return session&&(session.exp===undefined||session.exp>Date.now())?session:null;
 }catch{return null}
}
function cors(request,env){
 const origin=request.headers.get("Origin"),allowed=env.APP_ORIGIN||new URL(request.url).origin;
 if(origin!==allowed)return {};
 return {"Access-Control-Allow-Origin":origin,"Access-Control-Allow-Credentials":"true","Vary":"Origin"};
}
function sameOrigin(request,env){const origin=request.headers.get("Origin"),allowed=env.APP_ORIGIN?new URL(env.APP_ORIGIN).origin:new URL(request.url).origin;return !origin||origin===allowed}
function sameOriginMutation(request,env){const origin=request.headers.get("Origin");return !!origin&&sameOrigin(request,env)}
function constantTimeEqual(left,right){
 if(typeof left!=="string"||typeof right!=="string"||!left||!right)return false;
 const a=new TextEncoder().encode(left),b=new TextEncoder().encode(right);
 let diff=a.length^b.length;
 for(let i=0;i<Math.max(a.length,b.length);i++)diff|=(a[i%a.length]||0)^(b[i%b.length]||0);
 return diff===0;
}
// Reads at most maxBytes as the body streams in and cancels past the limit; Content-Length is only an early hint.
async function boundedJson(request,maxBytes=16384){
 const declared=request.headers.get("Content-Length");
 if(declared&&/^\d+$/.test(declared)&&Number(declared)>maxBytes)throw new Error("payload_too_large");
 const reader=request.body?.getReader(),chunks=[];let total=0;
 if(reader)for(;;){
  const {done,value}=await reader.read();
  if(done)break;
  total+=value.byteLength;
  if(total>maxBytes){await reader.cancel();throw new Error("payload_too_large")}
  chunks.push(value);
 }
 const bytes=new Uint8Array(total);let offset=0;
 for(const chunk of chunks){bytes.set(chunk,offset);offset+=chunk.byteLength}
 return JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(bytes));
}
async function session(request,env){
 const raw=cookie(request,COOKIE);
 return raw?unseal(raw,env.SESSION_ENCRYPTION_KEY):null;
}
async function githubUser(token){
 const response=await fetch("https://api.github.com/user",{headers:{Authorization:"Bearer "+token,Accept:"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"Aether-Chat"}});
 if(!response.ok)throw new Error("github_user_"+response.status);
 return response.json();
}
// Message ids start with "r" and 13 digits of (MAX_MS - creation ms), so the KV list (lexicographic) returns the
// NEWEST records first and one bounded list call of MAX_HISTORY keys is the whole history read: no enumeration of all
// keys (external audit 2026-12-18, remark B). Ids of earlier versions ("t" + ascending time, or UUIDs) are still read,
// but only while fewer than MAX_HISTORY "r" records exist; their 30-day TTL ends that path. A storage failure is an
// error, never an empty history; an unreadable single record is skipped and logged by its id only (AR-02/AR-05).
// 2026-12-19 (owner): chat records no longer expire; KV is a working copy, the permanent record is the hourly
// export into the private repository ecooorg/Aether-data (GET /api/export below).
const MAX_HISTORY=100,MAX_MS=9999999999999;
const messageId=(ms=Date.now(),suffix=crypto.randomUUID())=>"r"+String(MAX_MS-ms).padStart(13,"0")+"-"+suffix;
class StorageError extends Error{}
async function listKeys(env,prefix,limit){
 const keys=[];
 try{
  let cursor;
  do{
   const page=await env.AETHER_CHAT.list({prefix,limit:Math.min(1000,limit-keys.length),cursor});
   keys.push(...page.keys.map(item=>item.name));
   cursor=page.list_complete||keys.length>=limit?undefined:page.cursor;
  }while(cursor);
 }catch{throw new StorageError("kv_list_failed")}
 return keys;
}
async function readRecords(env,keys,prefix){
 let encrypted;
 try{encrypted=await Promise.all(keys.map(key=>env.AETHER_CHAT.get(key)))}
 catch{throw new StorageError("kv_read_failed")}
 const items=[];
 for(const [index,value] of encrypted.entries()){
  if(value===null)continue; // expired between list and get
  const item=await unseal(value,env.SESSION_ENCRYPTION_KEY);
  if(item&&typeof item.created_at==="string")items.push(item);
  else console.error(JSON.stringify({event:"chat_record_unreadable",id:keys[index].slice(prefix.length)}));
 }
 return items;
}
async function messages(env,login){
 const prefix="message:"+login+":";
 let keys=await listKeys(env,prefix+"r",MAX_HISTORY);
 if(keys.length<MAX_HISTORY){
  // transition only: records written before ids were reversed ("t" + ascending time, or UUIDs)
  const legacy=(await listKeys(env,prefix,Number.MAX_SAFE_INTEGER)).filter(key=>!key.slice(prefix.length).startsWith("r"));
  const timed=legacy.filter(key=>key.slice(prefix.length).startsWith("t")).sort();
  keys=[...keys,...legacy.filter(key=>!key.slice(prefix.length).startsWith("t")),...timed.slice(-(MAX_HISTORY-keys.length))];
 }
 const items=await readRecords(env,keys,prefix);
 return items.sort((a,b)=>a.created_at.localeCompare(b.created_at)).slice(-MAX_HISTORY);
}
async function message(env,login,id){
 const prefix="message:"+login+":";
 return (await readRecords(env,[prefix+id],prefix))[0]||null;
}
// Writes only the records passed in. Rewriting the whole history on every send let a stale copy overwrite a status
// another request had just set, and cost up to 100 KV writes per message (AR-03).
async function saveMessages(env,login,items){
 try{
  await Promise.all(items.map(async item=>env.AETHER_CHAT.put("message:"+login+":"+item.id,await seal(item,env.SESSION_ENCRYPTION_KEY))));
 }catch{throw new StorageError("kv_write_failed")}
}
export default {
 async fetch(request,env){
  try{return await route(request,env)}
  catch(error){
   if(!(error instanceof StorageError))throw error;
   console.error(JSON.stringify({event:"chat_storage_error",code:error.message}));
   return json({error:"storage_unavailable"},503,cors(request,env));
  }
 }
};
// GET /api/export: every chat record, decrypted, for the permanent archive. Authorised only by a GitHub Actions
// OIDC token minted for audience "aether-chat-export" by Aether_Lab's data-archive.yml on main (no shared secret).
const OIDC_ISSUER="https://token.actions.githubusercontent.com",EXPORT_AUDIENCE="aether-chat-export";
const EXPORT_WORKFLOW="ecooorg/Aether_Lab/.github/workflows/data-archive.yml@refs/heads/main";
async function verifyExportToken(request,fetcher=fetch){
 const token=(request.headers.get("Authorization")||"").replace(/^Bearer /,"");
 const parts=token.split(".");
 if(parts.length!==3)return false;
 try{
  const header=JSON.parse(new TextDecoder().decode(fromB64url(parts[0])));
  const claims=JSON.parse(new TextDecoder().decode(fromB64url(parts[1])));
  if(header.alg!=="RS256"||claims.iss!==OIDC_ISSUER||claims.aud!==EXPORT_AUDIENCE)return false;
  if(!(claims.exp*1000>Date.now())||claims.job_workflow_ref!==EXPORT_WORKFLOW||claims.ref!=="refs/heads/main")return false;
  const jwks=await (await fetcher(OIDC_ISSUER+"/.well-known/jwks")).json();
  const jwk=(jwks.keys||[]).find(item=>item.kid===header.kid);
  if(!jwk)return false;
  const key=await crypto.subtle.importKey("jwk",jwk,{name:"RSASSA-PKCS1-v1_5",hash:"SHA-256"},false,["verify"]);
  return await crypto.subtle.verify("RSASSA-PKCS1-v1_5",key,fromB64url(parts[2]),new TextEncoder().encode(parts[0]+"."+parts[1]));
 }catch{return false}
}
async function exportAll(env){
 const keys=await listKeys(env,"message:",Number.MAX_SAFE_INTEGER);
 const items=[];
 for(let i=0;i<keys.length;i+=50){
  const chunk=keys.slice(i,i+50);
  const values=await Promise.all(chunk.map(key=>env.AETHER_CHAT.get(key)));
  for(const [index,value] of values.entries()){
   if(value===null)continue;
   const item=await unseal(value,env.SESSION_ENCRYPTION_KEY);
   items.push(item?{key:chunk[index],...item}:{key:chunk[index],unreadable:true});
  }
 }
 return items.sort((a,b)=>String(a.created_at||"").localeCompare(String(b.created_at||"")));
}
async function route(request,env){
  const url=new URL(request.url),headers=cors(request,env);
  if(url.pathname==="/health"&&request.method==="GET")return json({ok:true,service:"aether-chat-api",commit:env.GIT_SHA||null});
  if(url.pathname==="/api/export"&&request.method==="GET"){
   if(!await verifyExportToken(request))return json({error:"forbidden"},403);
   return json({exported_at:new Date().toISOString(),messages:await exportAll(env)});
  }
  if(request.method==="OPTIONS"){
   if(!headers["Access-Control-Allow-Origin"])return new Response(null,{status:403});
   return new Response(null,{status:204,headers:{...headers,"Access-Control-Allow-Methods":"GET,POST,OPTIONS","Access-Control-Allow-Headers":"Content-Type,Authorization","Access-Control-Max-Age":"600"}});
  }
  if(url.pathname==="/auth/login"&&request.method==="GET"){
   const state=b64url(crypto.getRandomValues(new Uint8Array(24)));
   const verifier=b64url(crypto.getRandomValues(new Uint8Array(32)));
   const challenge=b64url(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(verifier)));
   const statePayload=b64url(new TextEncoder().encode(JSON.stringify({state,verifier})));
   const target=new URL("https://github.com/login/oauth/authorize");
   target.searchParams.set("client_id",env.GITHUB_APP_CLIENT_ID);
   target.searchParams.set("redirect_uri",url.origin+"/auth/callback");
   target.searchParams.set("state",state);
   target.searchParams.set("code_challenge",challenge);
   target.searchParams.set("code_challenge_method","S256");
   target.searchParams.set("login",OWNER);
   target.searchParams.set("allow_signup","false");
   const redirectHeaders=new Headers({Location:target.toString()});
   redirectHeaders.append("Set-Cookie",secureCookie(STATE_COOKIE,statePayload,300));
   return new Response(null,{status:302,headers:redirectHeaders});
  }
  if(url.pathname==="/auth/callback"&&request.method==="GET"){
   const state=url.searchParams.get("state")||"";
   let stateData=null;
   try{stateData=JSON.parse(new TextDecoder().decode(fromB64url(cookie(request,STATE_COOKIE))))}catch{}
   if(!state||state!==stateData?.state||!stateData?.verifier||!url.searchParams.get("code"))return json({error:"oauth_state_invalid"},400,headers);
   const exchange=await fetch("https://github.com/login/oauth/access_token",{method:"POST",headers:{Accept:"application/json","Content-Type":"application/json"},body:JSON.stringify({client_id:env.GITHUB_APP_CLIENT_ID,client_secret:env.GITHUB_APP_CLIENT_SECRET,code:url.searchParams.get("code"),state,code_verifier:stateData.verifier,redirect_uri:url.origin+"/auth/callback",repository_id:1405636802})});
   const auth=await exchange.json();
   if(!exchange.ok||!auth.access_token)return json({error:"oauth_exchange_failed"},502,headers);
   const user=await githubUser(auth.access_token);
   if((user.login||"").toLowerCase()!==OWNER)return json({error:"owner_only"},403,headers);
   const value=await seal({token:auth.access_token,login:user.login,exp:Date.now()+8*60*60*1000},env.SESSION_ENCRYPTION_KEY);
   const redirectHeaders=new Headers({Location:env.APP_ORIGIN||url.origin});
   redirectHeaders.append("Set-Cookie",secureCookie(COOKIE,value,8*60*60));
   redirectHeaders.append("Set-Cookie",secureCookie(STATE_COOKIE,"",0));
   return new Response(null,{status:302,headers:redirectHeaders});
  }
  if(url.pathname==="/api/result"&&request.method==="POST"){
   if(!env.AETHER_WORKFLOW_SECRET||!constantTimeEqual(request.headers.get("Authorization")||"","Bearer "+env.AETHER_WORKFLOW_SECRET))return json({error:"unauthorized"},401);
   let body;
   try{body=await boundedJson(request,20000)}catch(error){return json({error:error?.message==="payload_too_large"?"payload_too_large":"invalid_payload"},error?.message==="payload_too_large"?413:400)}
   if(typeof body.message_id!=="string"||typeof body.reply!=="string"||body.reply.length>12000)return json({error:"invalid_payload"},400);
   // direct reads by key (remark B): the answered message and its deterministic reply, no history listing
   if(!/^[A-Za-z0-9-]{1,120}$/.test(body.message_id))return json({error:"message_not_found"},404);
   const target=await message(env,OWNER,body.message_id);
   if(!target||target.id!==body.message_id||target.role!=="user")return json({error:"message_not_found"},404);
   // one deterministic reply key per message: a concurrent duplicate result writes the same record, not a second reply
   const replyAt=Math.max(Date.parse(target.created_at)||0,0)+1;
   const replyId=messageId(replyAt,"reply-"+body.message_id);
   const existing=await message(env,OWNER,replyId);
   if(existing&&existing.role==="assistant"&&existing.reply_to===body.message_id)return json({ok:true,duplicate:true});
   if(target.status!=="queued")return json({error:"message_not_pending"},409);
   target.status=body.status==="failed"?"failed":"completed";
   const reply={id:replyId,role:"assistant",content:body.reply,created_at:new Date().toISOString(),reply_to:body.message_id};
   await saveMessages(env,OWNER,[target,reply]);
   return json({ok:true});
  }
  if(url.pathname==="/api/diagnostics/publish"&&request.method==="POST"){
   if(!env.AETHER_WORKFLOW_SECRET||!constantTimeEqual(request.headers.get("Authorization")||"","Bearer "+env.AETHER_WORKFLOW_SECRET))return json({error:"unauthorized"},401);
   let body;
   try{body=await boundedJson(request,120000)}catch(error){return json({error:error?.message==="payload_too_large"?"payload_too_large":"invalid_payload"},error?.message==="payload_too_large"?413:400)}
   if(body?.schema!=="aether-diagnostics@1"||typeof body.generated_at!=="string"||!body.agents||typeof body.agents!=="object")return json({error:"invalid_diagnostics_snapshot"},400);
   if(!Number.isFinite(Date.parse(body.generated_at)))return json({error:"invalid_generated_at"},400);
   await env.AETHER_CHAT.put("diagnostics:latest",await seal(body,env.SESSION_ENCRYPTION_KEY),{expirationTtl:900});
   return json({ok:true,generated_at:body.generated_at});
  }
  if(url.pathname==="/config.js"&&request.method==="GET")return new Response("window.AETHER_API_URL = location.origin;\n",{headers:{"Content-Type":"application/javascript; charset=utf-8","Cache-Control":"no-store","X-Content-Type-Options":"nosniff"}});
  // Static PWA assets and runtime config are public; only /api/* is session-protected.
  if(env.ASSETS&&["GET","HEAD"].includes(request.method)&&!url.pathname.startsWith("/api/")&&!url.pathname.startsWith("/auth/"))return env.ASSETS.fetch(request);
  if(!sameOrigin(request,env)||(request.method==="POST"&&!sameOriginMutation(request,env)))return json({error:"origin_forbidden"},403);
  const current=await session(request,env);
  if(url.pathname==="/api/me"&&request.method==="GET")return json({authenticated:!!current,login:current?.login||null},200,headers);
  if(url.pathname==="/api/logout"&&request.method==="POST")return json({ok:true},200,{...headers,"Set-Cookie":secureCookie(COOKIE,"",0)});
  if(!current||current.login.toLowerCase()!==OWNER)return json({error:"authentication_required"},401,headers);
  if(url.pathname==="/api/diagnostics"&&request.method==="GET"){
   const cached=await env.AETHER_CHAT.get("diagnostics:latest");
   if(!cached)return json({snapshot:null},200,headers);
   const snapshot=await unseal(cached,env.SESSION_ENCRYPTION_KEY);
   if(!snapshot||snapshot.schema!=="aether-diagnostics@1")return json({error:"diagnostics_cache_unreadable"},503,headers);
   return json({snapshot},200,headers);
  }
  if(url.pathname==="/api/diagnostics/refresh"&&request.method==="POST"){
   if(!sameOriginMutation(request,env))return json({error:"origin_forbidden"},403,headers);
   const now=Date.now();
   const cached=await env.AETHER_CHAT.get("diagnostics:latest");
   const snapshot=cached?await unseal(cached,env.SESSION_ENCRYPTION_KEY):null;
   if(snapshot&&now-Date.parse(snapshot.generated_at)<45000)return json({ok:true,dispatched:false,reason:"snapshot_fresh"},200,headers);
   const lastDispatch=Number(await env.AETHER_CHAT.get("diagnostics:last-dispatch")||0);
   if(now-lastDispatch<60000)return json({ok:true,dispatched:false,reason:"dispatch_cooldown"},200,headers);
   const apiHeaders={Authorization:"Bearer "+current.token,Accept:"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"Aether-Control-Center"};
   const runsResponse=await fetch("https://api.github.com/repos/"+OWNER+"/"+REPO+"/actions/workflows/aether_diagnostics.yml/runs?branch=main&per_page=1",{headers:apiHeaders});
   if(!runsResponse.ok)return json({error:"diagnostics_run_lookup_failed",status:runsResponse.status},502,headers);
   const runs=await runsResponse.json(),latest=(runs.workflow_runs||[])[0];
   if(latest&&(latest.status!=="completed"||now-Date.parse(latest.created_at||0)<60000))return json({ok:true,dispatched:false,reason:"collector_running_or_recent"},200,headers);
   await env.AETHER_CHAT.put("diagnostics:last-dispatch",String(now),{expirationTtl:90});
   const dispatched=await fetch("https://api.github.com/repos/"+OWNER+"/"+REPO+"/actions/workflows/aether_diagnostics.yml/dispatches",{
    method:"POST",headers:{...apiHeaders,"Content-Type":"application/json"},body:JSON.stringify({ref:"main"})
   });
   if(!dispatched.ok)return json({error:"diagnostics_dispatch_failed",status:dispatched.status},502,headers);
   return json({ok:true,dispatched:true},202,headers);
  }
  if(url.pathname==="/api/messages"&&request.method==="GET")return json({messages:await messages(env,current.login)},200,headers);
  if(url.pathname==="/api/send"&&request.method==="POST"){
   let body;
   try{body=await boundedJson(request,24000)}catch(error){return json({error:error?.message==="payload_too_large"?"payload_too_large":"invalid_payload"},error?.message==="payload_too_large"?413:400,headers)}
   const text=String(body.message||"").trim();
   if(!text||text.length>6000)return json({error:"message_must_be_1_to_6000_chars"},400,headers);
   // Cloudflare rate limiting binding (atomic per location); the former KV get/put counter could be raced (AR-04)
   if(!env.SEND_LIMITER)return json({error:"rate_limiter_unavailable"},503,headers);
   if(!(await env.SEND_LIMITER.limit({key:"send:"+current.login}))?.success)return json({error:"rate_limited"},429,headers);
   const id=messageId(),list=await messages(env,current.login);
   const conversation_context=fitContext(text,list);
   const message={id,role:"user",content:text,created_at:new Date().toISOString(),status:"queued"};
   await saveMessages(env,current.login,[message]);
   const dispatched=await fetch("https://api.github.com/repos/"+OWNER+"/"+REPO+"/actions/workflows/"+WORKFLOW+"/dispatches",{
    method:"POST",headers:{Authorization:"Bearer "+current.token,Accept:"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","Content-Type":"application/json","User-Agent":"Aether-Chat"},
    body:JSON.stringify({ref:"main",inputs:{encrypted_payload:await seal({message:text,conversation_context},env.SESSION_ENCRYPTION_KEY),message_id:id}})
   });
   if(!dispatched.ok){
    message.status="failed";await saveMessages(env,current.login,[message]);
    return json({error:"workflow_dispatch_failed",status:dispatched.status},502,headers);
   }
   return json({ok:true,message_id:id},202,headers);
  }
  if(url.pathname==="/config.js"&&request.method==="GET")return new Response("window.AETHER_API_URL = location.origin;\n",{headers:{"Content-Type":"application/javascript; charset=utf-8","Cache-Control":"no-store"}});
  if(env.ASSETS)return env.ASSETS.fetch(request);
  return json({error:"not_found"},404,headers);
}
