// Tách nền bằng ISNet (github.com/xuebinqin/DIS, Apache 2.0), chạy bằng ONNX Runtime Web
const V='https://cdn.jsdelivr.net/npm/onnxruntime-web@1.24.3/dist/',MODEL='tach-nen-isnet.onnx',SIZE=45690924;
let sess;
async function model(){
  let store=null;try{store=await caches.open('tach-nen-v1');const h=await store.match(MODEL);if(h){const b=await h.arrayBuffer();if(b.byteLength===SIZE)return b}}catch(e){}
  const r=await fetch(MODEL);if(!r.ok)throw Error('không tải được mô hình');
  const u=new Uint8Array(SIZE),rd=r.body.getReader();let n=0,last=0;
  for(;;){const{done,value}=await rd.read();if(done)break;if(n+value.length>SIZE)throw Error('mô hình sai kích thước');u.set(value,n);n+=value.length;if(n/SIZE-last>.02){last=n/SIZE;postMessage({load:Math.min(.99,last)})}}
  if(n!==SIZE)throw Error('mô hình tải chưa đủ, hãy thử lại');
  try{await store?.put(MODEL,new Response(u.slice()))}catch(e){}return u.buffer;
}
async function start(){
  importScripts(V+'ort.webgpu.min.js');ort.env.wasm.wasmPaths=V;ort.env.wasm.numThreads=1;
  const m=await model();let s=null,gpu=false;
  if(self.navigator?.gpu)try{if(await navigator.gpu.requestAdapter()){s=await ort.InferenceSession.create(m.slice(0),{executionProviders:['webgpu']});gpu=true}}catch(e){s=null;gpu=false}
  s??=await ort.InferenceSession.create(m,{executionProviders:['wasm']});postMessage({load:1});return{s,gpu,m};
}
const go=async(k,x)=>{const o=await k.s.run({[k.s.inputNames[0]]:new ort.Tensor('float32',x,[1,3,1024,1024])}),t=o[k.s.outputNames[0]];return t.data};
let q=Promise.resolve();
onmessage=({data:{id,x,warm}})=>q=q.then(async()=>{
  if(warm){try{sess??=start().catch(e=>{sess=null;throw e});const k=await sess;if(k.gpu)await go(k,new Float32Array(3*1024*1024))}catch(e){}return}
  try{
    sess??=start().catch(e=>{sess=null;throw e});const k=await sess;let y;
    try{y=await go(k,x)}catch(e){if(!k.gpu)throw e;k.s=await ort.InferenceSession.create(k.m,{executionProviders:['wasm']});k.gpu=false;y=await go(k,x)}
    let a=1e9,b=-1e9;for(const v of y){if(v<a)a=v;if(v>b)b=v}
    // chỉ kéo giãn khi mô hình thật sự thấy vật, tránh phóng đại nhiễu
    const d=b>.3?b-a:1,m=new Float32Array(y.length);for(let i=0;i<m.length;i++)m[i]=(y[i]-a)/d;
    postMessage({id,mask:m,gpu:k.gpu},[m.buffer]);
  }catch(e){postMessage({id,error:e.message||String(e)})}
});
