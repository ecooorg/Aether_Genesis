const REPO="https://api.github.com/repos/ecooorg/Aether_Reverse";
const RAW="https://raw.githubusercontent.com/ecooorg/Aether_Reverse/main";
const $=id=>document.getElementById(id);
function card(title,status,detail,meta=""){
 const el=document.createElement("section");el.className="readiness-card";
 const h=document.createElement("h2");h.textContent=title;
 const st=document.createElement("div");st.className="readiness-status "+(status==="passed"?"pass":status==="failed"?"fail":"");
 st.textContent=status;
 const p=document.createElement("p");p.textContent=detail;
 const small=document.createElement("div");small.className="readiness-meta";small.textContent=meta;
 el.append(h,st,p,small);return el;
}
async function json(url){const r=await fetch(url,{headers:{Accept:"application/vnd.github+json"}});if(!r.ok)throw Error("GitHub API "+r.status);return r.json()}
async function text(url){const r=await fetch(url);if(!r.ok)throw Error("Source "+r.status);return r.text()}
async function load(){
 $("readiness-status").textContent="Checking main, Actions and the active task queue…";
 $("readiness-grid").replaceChildren();
 try{
  const [repoInfo,head,runs,queue,settings]=await Promise.all([
   json(REPO),json(REPO+"/commits/main"),json(REPO+"/actions/runs?branch=main&per_page=50"),
   text(RAW+"/NEXT.md"),text(RAW+"/aether/config/settings.yaml")
  ]);
  const latest={};
  for(const run of runs.workflow_runs||[]){if(!latest[run.name])latest[run.name]=run;}
  for(const name of ["Aether CI","Capabilities","Structure","Supply chain"]){
   const run=latest[name];
   $("readiness-grid").append(card(name,run?.status==="completed"?(run.conclusion==="success"?"passed":"failed"):"pending",
    run?run.conclusion||run.status:"No run found",
    run?"run #"+run.id+" · "+run.head_sha.slice(0,12):""));
  }
  const packages=queue.split("\n").filter(line=>/^### Package \d+ — /.test(line));
  const tasks=queue.split("\n").filter(line=>/^- A-\d{2}: /.test(line));
  const first=packages[0]||"No active package found";
  $("readiness-grid").append(
   card("Active AI task queue",packages.length?"in progress":"failed",first+" · "+tasks.slice(0,2).join(" · ")+" · "+tasks.length+" tracked acceptance tasks","Source: NEXT.md"),
   card("Cross-Evolution qualification",queue.includes("qualified_72h=false")?"pending":"unverified",
    queue.includes("qualified_72h=false")?"The 72-hour end-to-end cycle is not qualified.":"Qualification must be verified from current monitor evidence."),
   card("Self-evolution authority",/^\s*evolution_enabled:\s*false\s*$/m.test(settings)&&/^\s*test_evolution_enabled:\s*false\s*$/m.test(settings)?"passed":"failed",
    "Production and test self-evolution flags are checked directly from current settings.")
  );
  const disabled=/^\s*evolution_enabled:\s*false\s*$/m.test(settings)&&/^\s*test_evolution_enabled:\s*false\s*$/m.test(settings);
  $("evolution-state").textContent="self-evolution: "+(disabled?"disabled (both flags verified)":"not confirmed disabled");
  $("evolution-state").className="readiness-status "+(disabled?"pass":"fail");
  $("readiness-status").textContent="main HEAD: "+head.sha.slice(0,12)+" · pushed "+new Date(repoInfo.pushed_at).toLocaleString("ru-RU")+" · latest Actions status loaded";
 }catch(error){
  $("readiness-status").textContent="Could not refresh the data: "+String(error.message||error);
  $("readiness-grid").append(card("GitHub data","unavailable","Check the GitHub connection and refresh again."));
 }
}
$("refresh-readiness").addEventListener("click",load);load();
