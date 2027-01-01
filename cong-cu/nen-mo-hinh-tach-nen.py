import onnx,numpy as np,onnxruntime as ort,os
from onnx import numpy_helper as nh,helper as h,TensorProto as T
m=onnx.load('isnet.onnx'); o=m.graph.output[0]; del m.graph.output[:]; m.graph.output.append(o); onnx.save(m,'a.onnx')
so=ort.SessionOptions(); so.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_BASIC; so.optimized_model_filepath='b.onnx'; ort.InferenceSession('a.onnx',so,providers=['CPUExecutionProvider'])
m=onnx.load('b.onnx'); from collections import Counter; print(Counter(n.op_type for n in m.graph.node),m.opset_import)
new=[];keep=[]
for t in m.graph.initializer:
    a=nh.to_array(t)
    if a.dtype==np.float32 and a.ndim==4 and a.size>2000:
        s=np.abs(a).max((1,2,3),keepdims=True)/127; s[s==0]=1
        q=np.clip(np.round(a/s),-127,127).astype(np.int8); n=t.name
        keep+= [nh.from_array(q,n+'_q'),nh.from_array(s.astype(np.float32),n+'_s')]
        new+= [h.make_node('Cast',[n+'_q'],[n+'_c'],to=T.FLOAT),h.make_node('Mul',[n+'_c',n+'_s'],[n])]
    else: keep.append(t)
del m.graph.initializer[:]; m.graph.initializer.extend(keep)
ns=list(m.graph.node); del m.graph.node[:]; m.graph.node.extend(new+ns); del m.graph.value_info[:]
onnx.checker.check_model(m); onnx.save(m,'q.onnx'); print(os.path.getsize('q.onnx'))

# WebGPU chưa nhận MaxPool có ceil_mode=1. Đầu vào 1024 chia hết nên đặt 0 vẫn cho kết quả y hệt.
m=onnx.load('q.onnx')
for n in m.graph.node:
    for a in n.attribute:
        if n.op_type=='MaxPool' and a.name=='ceil_mode': a.i=0
keep=[o for o in m.opset_import if o.domain in('','ai.onnx')]; del m.opset_import[:]; m.opset_import.extend(keep)
onnx.save(m,'tach-nen-isnet.onnx')
