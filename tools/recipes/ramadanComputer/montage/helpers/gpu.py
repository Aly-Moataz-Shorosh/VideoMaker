import os,sys,ctypes
D=r'E:\root\_assets\programs\black magic'
os.environ['PATH']=D+';'+os.environ['PATH']; os.add_dll_directory(D)
for n in ('cublasLt64_12.dll','cublas64_12.dll'):
    try: ctypes.WinDLL(os.path.join(D,n))
    except OSError as e: print(n,e)
