import { useEffect, useMemo, useState } from "react";

type Doc = { id:number; reg_number:string; doc_date:string; kind:string; kind_label:string; subject:string; author:string; status:string; status_label:string };
const API = import.meta.env.VITE_API_URL || "http://localhost:8000/api";
const labels: Record<string,string> = { incoming:"Входящий", outgoing:"Исходящий", internal:"Внутренний" };

export default function App() {
  const [docs,setDocs] = useState<Doc[]>([]);
  const [search,setSearch] = useState("");
  const [error,setError] = useState("");
  const [subject,setSubject] = useState("");
  const [author,setAuthor] = useState("");
  const [kind,setKind] = useState("incoming");
  const [busy,setBusy] = useState(false);
  async function load(q=search) {
    try { setError(""); const r=await fetch(`${API}/documents/?search=${encodeURIComponent(q)}`); if(!r.ok) throw new Error("Не удалось загрузить документы"); setDocs(await r.json()); }
    catch(e) { setError(e instanceof Error ? e.message : "Ошибка API"); }
  }
  useEffect(()=>{ load(""); },[]);
  useEffect(()=>{ const t=setTimeout(()=>load(search),250); return ()=>clearTimeout(t); },[search]);
  async function create(e:React.FormEvent) {
    e.preventDefault(); if(!subject.trim()) return;
    setBusy(true);
    try {
      const r=await fetch(`${API}/documents/`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({subject,author,kind,status:"registered"})});
      if(!r.ok) throw new Error("Не удалось создать документ");
      setSubject(""); setAuthor(""); await load();
    } catch(e) { setError(e instanceof Error ? e.message : "Ошибка сохранения"); }
    finally { setBusy(false); }
  }
  const counts=useMemo(()=>({all:docs.length,incoming:docs.filter(d=>d.kind==="incoming").length,active:docs.filter(d=>d.status!=="archived").length}),[docs]);
  return <main className="shell">
    <header><div className="brand">DF</div><div><h1>DocumentFlow</h1><p>Электронное делопроизводство организации</p></div><span className="tag">Учебный MVP</span></header>
    <section className="stats"><article><small>Документов в списке</small><b>{counts.all}</b></article><article><small>Входящие</small><b>{counts.incoming}</b></article><article><small>Активные</small><b>{counts.active}</b></article></section>
    <section className="panel"><h2>Новый документ</h2><form onSubmit={create} className="form">
      <input value={subject} onChange={e=>setSubject(e.target.value)} placeholder="Тема документа" required />
      <input value={author} onChange={e=>setAuthor(e.target.value)} placeholder="Автор / отправитель" />
      <select value={kind} onChange={e=>setKind(e.target.value)}>{Object.entries(labels).map(([v,l])=><option value={v} key={v}>{l}</option>)}</select>
      <button disabled={busy}>{busy?"Сохранение…":"Зарегистрировать"}</button>
    </form></section>
    <section className="panel"><div className="listhead"><h2>Реестр документов</h2><input className="search" value={search} onChange={e=>setSearch(e.target.value)} placeholder="Поиск по номеру, теме, автору" /></div>
      {error && <p className="error">{error}. Проверьте, что backend запущен.</p>}
      <div className="tablewrap"><table><thead><tr><th>Номер</th><th>Дата</th><th>Тип</th><th>Тема</th><th>Автор</th><th>Статус</th></tr></thead><tbody>
      {docs.map(d=><tr key={d.id}><td className="mono">{d.reg_number}</td><td>{d.doc_date}</td><td>{d.kind_label || labels[d.kind]}</td><td>{d.subject}</td><td>{d.author || "—"}</td><td><span className="status">{d.status_label || d.status}</span></td></tr>)}
      {!docs.length && <tr><td colSpan={6} className="empty">Документы пока не добавлены</td></tr>}
      </tbody></table></div>
    </section>
    <footer>DocumentFlow · Проект по дисциплине «Проектная деятельность в ИТ»</footer>
  </main>;
}
