import numpy as np
import matplotlib.pyplot as plt

rng=np.random.default_rng(seed=42); model_names=['Logistic Regression','Random Forest','SVM','KNN','Gradient Boosting']
accuracy_mean=np.array([.94,.96,.95,.91,.97]); cv_scores=accuracy_mean[:,None]+rng.normal(0,.02,size=(5,10))
metrics={'Precision':[.93,.96,.95,.90,.97],'Recall':[.94,.95,.94,.92,.96],'F1':[.935,.955,.945,.91,.965],'Accuracy':[.94,.96,.95,.91,.97]}
fig=plt.figure(figsize=(14,10)); ax1=fig.add_subplot(2,2,1); bars=ax1.bar(model_names,accuracy_mean); ax1.bar_label(bars,fmt='%.3f'); ax1.tick_params(axis='x',rotation=25); ax1.set_title('Mean accuracy')
ax2=fig.add_subplot(2,2,2); ax2.boxplot(cv_scores.T,tick_labels=model_names); ax2.tick_params(axis='x',rotation=25); ax2.set_title('10-fold CV scores')
ax3=fig.add_subplot(2,2,3,projection='polar'); categories=list(metrics); angles=np.linspace(0,2*np.pi,len(categories),endpoint=False); angles=np.r_[angles,angles[0]]
for i,name in enumerate(model_names):
    values=[metrics[m][i] for m in categories]; ax3.plot(angles,np.r_[values,values[0]],'o-',label=name)
ax3.set_xticks(angles[:-1],categories); ax3.set_title('Metrics radar'); ax3.legend(fontsize=7,loc='upper right',bbox_to_anchor=(1.4,1.1))
ax4=fig.add_subplot(2,2,4); sizes=np.linspace(.1,1,8)
for name,base in [('Gradient Boosting',.70),('KNN',.63)]:
    train=base+.25*(1-np.exp(-5*sizes)); validation=base+.22*(1-np.exp(-3*sizes)); ax4.plot(sizes,train,'o--',label=name+' train'); ax4.plot(sizes,validation,'o-',label=name+' validation')
ax4.set(title='Simulated learning curves',xlabel='Training fraction',ylabel='Score'); ax4.legend(fontsize=7); fig.tight_layout(); plt.show()
