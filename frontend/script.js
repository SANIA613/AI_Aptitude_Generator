
async function generate(){
 const topic=document.getElementById('topic').value;
 const difficulty=document.getElementById('difficulty').value;
 document.getElementById('output').innerText='Generating...';
 const res=await fetch('http://127.0.0.1:5000/generate',{
  method:'POST',
  headers:{'Content-Type':'application/json'},
  body:JSON.stringify({topic,difficulty})
 });
 const data=await res.json();
 document.getElementById('output').innerText=data.result;
}
