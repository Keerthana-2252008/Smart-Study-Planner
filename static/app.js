const defaultSubjects = [
  {subject:"Mathematics",hours:3,priority:10},
  {subject:"Python Programming",hours:2,priority:9},
  {subject:"Data Structures",hours:3,priority:10},
  {subject:"Database",hours:2,priority:7},
  {subject:"Computer Networks",hours:2,priority:6},
  {subject:"Operating Systems",hours:3,priority:8},
  {subject:"Web Technology",hours:2,priority:7},
  {subject:"Statistics",hours:2,priority:6}
];

const subjectList = document.getElementById("subjectList");
const toast = document.getElementById("toast");
let toastTimer;

function showToast(message){
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(()=>toast.classList.remove("show"),3200);
}

function addSubjectRow(subject="", hours="", priority=""){
  if(subjectList.children.length >= 20){showToast("You can add up to 20 subjects.");return;}
  const row=document.createElement("div");
  row.className="subject-row";
  row.innerHTML=`
    <input class="subject-name" type="text" maxlength="60" placeholder="Subject name" aria-label="Subject name">
    <input class="subject-hours" type="number" min="1" max="100" step="1" placeholder="Hours" aria-label="Study hours">
    <input class="subject-priority" type="number" min="1" max="100" step="1" placeholder="Priority" aria-label="Priority">
    <button class="remove-btn" type="button" aria-label="Remove subject" title="Remove subject">×</button>`;
  row.querySelector(".subject-name").value=subject;
  row.querySelector(".subject-hours").value=hours;
  row.querySelector(".subject-priority").value=priority;
  row.querySelector(".remove-btn").addEventListener("click",()=>{
    row.remove(); updateSubjectCount();
  });
  subjectList.appendChild(row);
  updateSubjectCount();
}

function updateSubjectCount(){
  const count=subjectList.children.length;
  document.getElementById("subjectCount").textContent=`${count} subject${count===1?"":"s"}`;
  document.getElementById("subjectStat").textContent=count;
}

function readSubjects(){
  const rows=[...subjectList.querySelectorAll(".subject-row")];
  return rows.map(row=>({
    subject:row.querySelector(".subject-name").value.trim(),
    hours:Number(row.querySelector(".subject-hours").value),
    priority:Number(row.querySelector(".subject-priority").value)
  }));
}

function renderBars(targetId, results, key, suffix){
  const target=document.getElementById(targetId);
  const max=Math.max(...results.map(r=>Number(r[key])),0.000001);
  target.innerHTML="";
  results.forEach(r=>{
    const value=Number(r[key]);
    const row=document.createElement("div");
    row.className="bar-row";
    const name=document.createElement("div");name.className="bar-name";name.textContent=r.name;
    const track=document.createElement("div");track.className="bar-track";
    const fill=document.createElement("div");fill.className="bar-fill";fill.style.width=`${Math.max(value/max*100,value>0?1:0)}%`;
    track.appendChild(fill);
    const amount=document.createElement("div");amount.className="bar-value";amount.textContent=`${value.toFixed(key==="time_ms"?4:0)}${suffix}`;
    row.append(name,track,amount);target.appendChild(row);
  });
}

function renderResults(data){
  document.getElementById("hoursStat").innerHTML=`${data.max_hours} <small>hrs</small>`;
  document.getElementById("subjectStat").textContent=data.subject_count;
  document.getElementById("priorityStat").textContent=data.best_priority;
  document.getElementById("resultStatus").textContent="Plan generated";
  document.getElementById("emptyState").classList.add("hidden");
  document.getElementById("resultsContent").classList.remove("hidden");

  const best=Math.max(...data.results.map(r=>r.priority));
  const table=document.getElementById("resultsTable");table.innerHTML="";
  data.results.forEach(r=>{
    const tr=document.createElement("tr");
    const values=[r.name,`${r.hours} hrs`,r.priority,`${r.time_ms.toFixed(6)} ms`];
    values.forEach(v=>{const td=document.createElement("td");td.textContent=v;tr.appendChild(td);});
    const resultCell=document.createElement("td");
    if(r.priority===best){const tag=document.createElement("span");tag.className="best-tag";tag.textContent="Best score";resultCell.appendChild(tag);}
    else {resultCell.textContent="—";}
    tr.appendChild(resultCell);table.appendChild(tr);
  });

  renderBars("priorityChart",data.results,"priority","");
  renderBars("timeChart",data.results,"time_ms"," ms");

  const grid=document.getElementById("selectedGrid");grid.innerHTML="";
  data.results.forEach(r=>{
    const card=document.createElement("div");card.className="selected-card";
    const heading=document.createElement("h4");heading.textContent=r.name;
    card.appendChild(heading);
    if(r.selected.length){
      const ul=document.createElement("ul");
      r.selected.forEach(s=>{const li=document.createElement("li");li.textContent=s;ul.appendChild(li);});
      card.appendChild(ul);
    }else{
      const empty=document.createElement("p");empty.className="none";empty.textContent="No subjects fit within the available hours.";card.appendChild(empty);
    }
    const meta=document.createElement("div");meta.className="selected-meta";
    meta.textContent=`${r.hours} study hours  ·  ${r.priority} total priority`;
    card.appendChild(meta);grid.appendChild(card);
  });
  const greedy=data.results.find(r=>r.name==="Greedy");
  const exact=data.results.find(r=>r.name==="Dynamic Programming");
  document.getElementById("conclusion").textContent=
    `Dynamic Programming achieved a priority of ${exact.priority} within ${exact.hours} hours. `+
    `Greedy achieved ${greedy.priority}. Greedy is a fast heuristic and is not guaranteed to find the optimal 0/1 Knapsack solution. `+
    `Execution times vary by device and input.`;
}

document.getElementById("addSubject").addEventListener("click",()=>addSubjectRow());
document.getElementById("generatePlan").addEventListener("click",async()=>{
  const button=document.getElementById("generatePlan");
  const subjects=readSubjects();
  const maxHours=Number(document.getElementById("maxHours").value);
  if(!Number.isInteger(maxHours)||maxHours<1||maxHours>100){showToast("Available hours must be a whole number from 1 to 100.");return;}
  if(!subjects.length){showToast("Please add at least one subject.");return;}
  if(subjects.some(s=>!s.subject||!Number.isInteger(s.hours)||s.hours<1||s.hours>100||!Number.isInteger(s.priority)||s.priority<1||s.priority>100)){
    showToast("Please complete every subject with valid whole-number hours and priority.");return;
  }
  const names=subjects.map(s=>s.subject.toLowerCase());
  if(new Set(names).size!==names.length){showToast("Please make sure every subject name is unique.");return;}
  if(subjects.length>20){showToast("Please use 20 subjects or fewer for this algorithm comparison.");return;}
  button.disabled=true;button.innerHTML="Calculating your plan…";
  try{
    const response=await fetch("/api/plan",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({subjects,max_hours:maxHours})});
    const data=await response.json();
    if(!response.ok)throw new Error(data.error||"Could not generate the plan.");
    renderResults(data);
    document.getElementById("results").scrollIntoView({behavior:"smooth",block:"start"});
    showToast("Your algorithm comparison is ready.");
  }catch(error){showToast(error.message||"Something went wrong. Please try again.");}
  finally{button.disabled=false;button.innerHTML='<span>✦</span> Generate my study plan <span class="button-arrow">→</span>';}
});

document.getElementById("maxHours").addEventListener("input",e=>{
  const value=e.target.value;
  if(value && Number(value)>=1 && Number(value)<=100)document.getElementById("hoursStat").innerHTML=`${Number(value)} <small>hrs</small>`;
});

defaultSubjects.forEach(s=>addSubjectRow(s.subject,s.hours,s.priority));
