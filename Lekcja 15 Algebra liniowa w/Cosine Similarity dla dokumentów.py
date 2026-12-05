import numpy as np

terms=['model','data','learn','python','vector','matrix','class','test','feature','result']
tf=np.array([[2,1,3,1,0,0,1,0,1,1],[1,2,2,1,1,0,1,1,2,1],[0,1,1,2,2,2,0,1,1,1],[1,0,2,0,0,1,3,2,1,2],[0,2,1,1,1,1,1,3,2,2]],dtype=float)
norm=np.linalg.norm(tf,axis=1,keepdims=True)
if np.any(norm==0): raise ValueError('Document with empty TF vector.')
unit=tf/norm; similarity=unit@unit.T
print('Vocabulary:',terms); print('Cosine similarity matrix:\n',np.round(similarity,3))
pair=np.unravel_index(np.argmax(similarity-np.eye(5)),similarity.shape)
print('Most similar distinct documents:',pair,'score=',similarity[pair])
print('Summary: TF document vectors were compared using cosine similarity.')
