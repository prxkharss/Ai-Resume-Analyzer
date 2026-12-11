import React,{useState} from 'react'
import {createRoot} from 'react-dom/client'
import './styles.css'

function Score({label,value}){return <div className="score"><span>{label}</span><b>{value}<small>/100</small></b></div>}

function App(){
 const [file,setFile]=useState(null),[jd,setJd]=useState(''),[result,setResult]=useState(null),[loading,setLoading]=useState(false),[error,setError]=useState('')
 async function analyze(e){
  e.preventDefault()
  if(!file||!jd.trim()) return setError('Upload a resume and paste a job description.')
  setLoading(true);setError('');setResult(null)
  try{
   const f=new FormData();f.append('resume',file);f.append('job_description',jd)
   const r=await fetch('http://127.0.0.1:8000/api/analyze',{method:'POST',body:f}),d=await r.json()
   if(!r.ok) throw Error(d.detail||'Analysis failed.')
   setResult(d)
  }catch(e){setError(e.message)}finally{setLoading(false)}
 }
 return <div className="app">
  <header><div className="logo">Resume<span>AI</span></div><div>AI-Powered Resume Analysis</div></header>
  <main>
   <section className="hero"><label>CAREER INTELLIGENCE</label><h1>Make your resume<br/><em>job-ready.</em></h1><p>Upload your resume, add a job description, and get an instant ATS and skill-match analysis.</p></section>
   <form className="panel" onSubmit={analyze}>
    <label>YOUR RESUME</label><input type="file" accept=".pdf,.docx" onChange={e=>setFile(e.target.files[0])}/><small>{file?`✓ ${file.name}`:'PDF or DOCX · max 5 MB'}</small>
    <label>JOB DESCRIPTION</label><textarea rows="8" value={jd} onChange={e=>setJd(e.target.value)} placeholder="Paste the job description here..."/>
    <button disabled={loading}>{loading?'Analyzing…':'Analyze Resume →'}</button>
    {error&&<div className="error">{error}</div>}
   </form>
   {result&&<section className="results">
    <div className="scores"><Score label="ATS Score" value={result.ats_score}/><Score label="Job Match" value={result.job_match_score}/><Score label="Resume Quality" value={result.quality_score}/></div>
    <div className="cards"><Card title="Skills detected" items={result.skills}/><Card title="Missing skills" items={result.missing_skills} warn/></div>
    <div className="cards"><Card title="Matched skills" items={result.matched_skills}/><Card title="Sections detected" items={result.sections_detected}/></div>
    <article><h2>Recommendations</h2><ol>{result.recommendations.map((x,i)=><li key={i}>{x}</li>)}</ol></article>
   </section>}
  </main>
 </div>
}
function Card({title,items,warn}){return <article><h2>{title}</h2><div className="chips">{items.length?items.map(x=><span className={warn?'warn':''} key={x}>{warn?'⚠ ':''}{x}</span>):<span>None detected</span>}</div></article>}
createRoot(document.getElementById('root')).render(<App/>)
