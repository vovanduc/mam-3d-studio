import React, { Suspense, useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Canvas } from '@react-three/fiber';
import { OrbitControls, useGLTF } from '@react-three/drei';
import './style.css';

const editions = [['01','Sitting'],['02','Standing'],['03','Lying'],['04','Football'],['05','Sleeping']];
function Dog({path}:{path:string}) {
  const {scene} = useGLTF(path);
  return <primitive object={scene.clone()} scale={1} />;
}
function App() {
  const [edition,setEdition]=useState('01');
  const [exists,setExists]=useState(false);
  const [size,setSize]=useState('50');
  const [accessory,setAccessory]=useState('red-scarf');
  const [name,setName]=useState('MẮM');
  const path='/models/mam-'+edition+'.glb';
  useEffect(()=>{let alive=true;setExists(false);fetch(path,{method:'HEAD'}).then(r=>{if(alive)setExists(r.ok)}).catch(()=>{if(alive)setExists(false)});return ()=>{alive=false}},[path]);
  function save() {
    const data={edition:'MAM-'+edition,sizeMm:Number(size),accessory,name,status:exists?'mesh-review':'concept-only',printValidated:false};
    const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='mam-review.json';a.click();URL.revokeObjectURL(url);
  }
  return <main><header><strong>MẮM <span>3D STUDIO</span></strong><small>REAL MESH REVIEW · V0.1</small></header>
    <section className="layout"><div className="viewer">
      {exists?<Canvas camera={{position:[2.5,1.7,3.5],fov:43}}><color attach="background" args={['#222832']}/><ambientLight intensity={1.5}/><directionalLight position={[4,5,6]} intensity={2}/><Suspense fallback={null}><Dog path={path}/></Suspense><OrbitControls makeDefault/></Canvas>:
      <div className="missing"><div className="placeholder">◌</div><h2>Chưa có mô hình 3D thật</h2><p>Đang chờ master sculpt của Mắm. Không dựng chó giả bằng những khối hình học.</p><code>{path}</code></div>}
      <footer>{exists?'ACTUAL GLB PREVIEW — NOT PRINT VALIDATED':'CONCEPT ONLY — MODEL NOT AVAILABLE'}</footer>
    </div><aside><h2>Thiết kế</h2><label>Phiên bản</label><div className="options">{editions.map(([id,title])=><button key={id} className={edition===id?'active':''} onClick={()=>setEdition(id)}>MAM-{id}<small>{title}</small></button>)}</div>
      <label>Kích thước dự kiến</label><select value={size} onChange={e=>setSize(e.target.value)}><option value="35">35 mm</option><option value="50">50 mm</option><option value="80">80 mm</option><option value="120">120 mm</option></select>
      <label>Phụ kiện (ghi nhận yêu cầu)</label><select value={accessory} onChange={e=>setAccessory(e.target.value)}><option value="red-scarf">Khăn đỏ</option><option value="blue-scarf">Khăn xanh</option><option value="collar">Vòng cổ</option><option value="none">Không phụ kiện</option></select>
      <label>Tên trên sản phẩm (yêu cầu)</label><input value={name} onChange={e=>setName(e.target.value)} maxLength={20}/>
      <p className="note">Thông số đang được lưu để review, không tự thay đổi hình học của file GLB.</p><button className="save" onClick={save}>Lưu cấu hình JSON</button>
    </aside></section></main>;
}
createRoot(document.getElementById('root')!).render(<App/>);
