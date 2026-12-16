"""Generate scientific figures from aggregate survey data."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def visualize(d, g, figs):
    plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
    def save(fig,name):
        fig.tight_layout(); fig.savefig(figs/(name+'.pdf'),bbox_inches='tight'); fig.savefig(figs/(name+'.png'),dpi=300,bbox_inches='tight'); plt.close(fig)
    def bars(key,pop,name,title):
        c=d[pop][key]; labels=d['labels'][key]; vals=[c.get(str(i),0) for i in range(1,len(labels)+1)]; n=sum(vals)
        fig,ax=plt.subplots(figsize=(5.5,2.9)); b=ax.barh(labels[::-1],vals[::-1],color='#286A8C'); ax.bar_label(b,padding=3,labels=[f'{v} ({100*v/n:.1f}%)' for v in vals[::-1]]); ax.set_xlim(0,max(vals)*1.32); ax.set_xlabel('Respondents'); ax.set_title(f'{title} (valid n={n})'); save(fig,name)
    bars('method','all_counts','ai_methods','Usual coding approach')
    bars('speed','ai_user_counts','perceived_speed','Perceived effect on speed')
    bars('independent','ai_user_counts','independent_accuracy','Self-reported independent accuracy')
    fig,ax=plt.subplots(figsize=(5.8,3.2)); methods=[2,3]; left=[0,0]; colors=['#8E4054','#C67466','#D9B77D','#84A9B6','#286A8C']
    for i,color in enumerate(colors,1):
        vals=[100*g[j].count(i)/len(g[j]) for j in methods]; ax.barh([f'{d["labels"]["method"][j-1]} (n={len(g[j])})' for j in methods],vals,left=left,color=color,label=d['labels']['independent'][i-1]); left=[l+v for l,v in zip(left,vals)]
    ax.set_xlim(0,100); ax.set_xlabel('Respondents (%)'); ax.legend(loc='upper center',bbox_to_anchor=(0.5,-0.25),ncol=2,fontsize=8,frameon=False); ax.set_title('Independent accuracy by AI approach'); save(fig,'hints_vs_solutions')
    fig,ax=plt.subplots(figsize=(7.4,1.7)); ax.axis('off'); steps=['Google Forms\n68 responses','Consent filter\n67 included','Harmonize\nRU / KZ','Aggregate\nordinal counts','Analyze\n4 exploratory tests']
    for i,s in enumerate(steps):
        x=.1+i*.2; ax.text(x,.5,s,ha='center',va='center',fontsize=9,bbox={'boxstyle':'round,pad=.5','fc':'#E8F2F6','ec':'#286A8C'},transform=ax.transAxes)
        if i<4: ax.annotate('',xy=(x+.135,.5),xytext=(x+.07,.5),xycoords='axes fraction',arrowprops={'arrowstyle':'->','color':'#286A8C'})
    save(fig,'research_pipeline')

if __name__ == "__main__":
    from process_data import analyze
    visualize(*analyze())
