"""Five publication figures rendered exclusively from frozen Gate0–2 artifacts.

No source table is changed and no statistical test or biological effect is inferred.
"""
from pathlib import Path
import hashlib,json,math,textwrap
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from gate3_4_geometry import tag,audit,RESULTS
from gate3_4_style import presentation
from matplotlib.patches import Rectangle, FancyBboxPatch, Patch
from matplotlib.lines import Line2D

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures'
SOURCES={}; DATA={}; LEGENDS={}; FIGURES={}; FIGURE_TEXT={}
NAMES=['Figure1_PRISMA_Evidence_Architecture','Figure2_Human_DualTrack_and_Canine_4State','Figure3_Flux_Decoupling_and_Evidence_Gaps','Figure4_Mature_Surface_Conservation_and_Static_Trap','Figure5_Translational_Triage_Landscape']
BLUE='#0F4D92'; LIGHTBLUE='#DCEAF4'; RED='#B64342'; PALE_RED='#F6CFCB'; TEAL='#42949E'; GREEN='#3D886A'; PALE_GREEN='#DDF3DE'; GRAY='#E9E9E9'; DARK='#424242'; GOLD='#D89C25'; PALE_GOLD='#FFF0CD'; PURPLE='#84548F'
RISK={'LOW':PALE_GREEN,'MODERATE':PALE_GOLD,'HIGH':PALE_RED,'NA':GRAY}
STATE={'SIG_UP':PALE_RED,'SIG_DOWN':LIGHTBLUE,'QUANTIFIED_NS':PALE_GREEN,'NOT_DETECTED_OR_NOT_REPORTED':GRAY,'DISCORDANT':PALE_GOLD,'NOT_REPORTED':GRAY}
PRIMARY='primary_include_flagged_source'; SENS='exclude_count_discrepancy_parent'
PT='Primary_All_Bidirectional'; ST='Sensitivity_No_IOVS'
plt.rcParams.update({'font.family':['Arial','Helvetica','DejaVu Sans'],'font.size':8,'axes.titlesize':10,'axes.labelsize':8,'xtick.labelsize':7,'ytick.labelsize':7,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'legend.frameon':False,'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white'})


def load(path,sep='\t'):
    p=ROOT/path;SOURCES[path]=hashlib.sha256(p.read_bytes()).hexdigest()
    return pd.read_csv(p,sep=sep,keep_default_na=False)


def js(path):
    p=ROOT/path;SOURCES[path]=hashlib.sha256(p.read_bytes()).hexdigest();return json.loads(p.read_text())


def truth(x):return str(x).lower()=='true'
def num(x):
    try:return float(x)
    except (ValueError,TypeError):return np.nan

def clean(x):
    if isinstance(x,dict):return {str(k):clean(v)for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [clean(v)for v in x]
    if isinstance(x,np.generic):return clean(x.item())
    if isinstance(x,float)and not math.isfinite(x):return None
    return x

def records(d,columns=None):return clean(d[columns].to_dict('records')if columns else d.to_dict('records'))

def title(ax,letter,text):
    ax.set_title(text,loc='left',pad=12,fontweight='bold')
    ax.text(-.075,1.055,letter,transform=ax.transAxes,fontweight='bold',fontsize=13,va='bottom')

def foot(fig,text,y=.018):pass  # Detailed scientific boundaries stay in the synchronized caption.

def export(fig,name,legend):
    OUT.mkdir(parents=True,exist_ok=True)
    from matplotlib.text import Text
    for t in fig.findobj(Text):
        if t.get_text():t.set_fontsize(max(13.3 if name==NAMES[4] else 12,t.get_fontsize()))
    fig.canvas.draw()
    renderer=fig.canvas.get_renderer();bounds=fig.bbox
    audit(fig,name)
    FIGURE_TEXT[name]=[t.get_text()for t in fig.findobj(Text)if t.get_visible()and t.get_text()]
    outside=[t.get_text()for t in fig.findobj(Text)if t.get_visible()and t.get_text()and not (bounds.x0-2<=t.get_window_extent(renderer).x0 and t.get_window_extent(renderer).x1<=bounds.x1+2 and bounds.y0-2<=t.get_window_extent(renderer).y0 and t.get_window_extent(renderer).y1<=bounds.y1+2)]
    fig.savefig(OUT/(name+'.png'),dpi=300,bbox_inches=None)
    fig.savefig(OUT/(name+'.tiff'),dpi=600,bbox_inches=None,pil_kwargs={'compression':'tiff_lzw'})
    fig.savefig(OUT/(name+'.pdf'),dpi=600,bbox_inches=None,metadata={'Creator':'Frozen-data Gate3 figure renderer','CreationDate':None,'ModDate':None})
    LEGENDS[name]=presentation(legend)
    FIGURES[name]={'size_inches':list(fig.get_size_inches()),'raster_dpi':600,'png_dpi':300,'minimum_font_pt':13.3 if name==NAMES[4] else 12,'text_outside_canvas':outside,'nominal_final_width_inches':7.0,'minimum_final_font_pt':(13.3 if name==NAMES[4] else 12)*7.0/fig.get_size_inches()[0],'pdf':'Vector text, paths and patches; no raster heatmap','outputs':{ext:hashlib.sha256((OUT/(name+'.'+ext)).read_bytes()).hexdigest()for ext in ['png','tiff','pdf']}}
    plt.close(fig)


def box(ax,xy,w,h,text,color=LIGHTBLUE,fontsize=9):
    ax.add_patch(FancyBboxPatch(xy,w,h,boxstyle='round,pad=0.012,rounding_size=.02',facecolor=color,edgecolor='#9AA5AD',linewidth=.7))
    ax.text(xy[0]+w/2,xy[1]+h/2,text,ha='center',va='center',fontsize=fontsize,linespacing=1.45)

def arrow(ax,a,b):ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'-|>','color':'#6E7880','lw':1})


def figure1():
    name=NAMES[0]
    ledger=load('data/processed/prisma_audit_ledger_gate0.csv',',')
    old=load('data/processed/gate1/study_design_audit.tsv');new=load('data/processed/gate1_5/new_cohort_registry.tsv')
    evidence=load('data/processed/gate1/gene_direction_evidence.tsv')
    counts=ledger.inclusion_status.value_counts().to_dict();reasons=ledger[ledger.inclusion_status.eq('EXCLUDE')].exclusion_reason.value_counts()
    newparent=new[new.is_new_independent_parent.map(truth)];completion=new[~new.is_new_independent_parent.map(truth)]
    kcs=old[old.disease_subtype.eq('Canine-KCS')]
    canine=evidence[evidence.source_species.astype(str).str.contains('Canis',case=False)&evidence.cohort_id.isin(kcs.cohort_id)]
    doggenes=sorted(canine[canine.strict_pair_eligible.map(truth)&canine.direction.isin(['UP','DOWN'])].ortholog_key.dropna().unique())
    fig=plt.figure(figsize=(10.5,8.5));gs=fig.add_gridspec(1,2,width_ratios=[.80,1.15],left=.04,right=.98,bottom=.19,top=.90,wspace=.85)
    a=fig.add_subplot(gs[0]);a.axis('off');a.set_xlim(0,1);a.set_ylim(0,1);title(a,'A','Search records and\nevidence units')
    box(a,(.08,.84),.84,.12,f'{len(ledger):,} database / literature\nrecords; deduplicated inventory',fontsize=10)
    arrow(a,(.5,.84),(.5,.79));box(a,(.08,.65),.84,.13,f"Title / abstract screen\n{counts['EXCLUDE']:,} excluded;\n{len(ledger)-counts['EXCLUDE']:,} retained / pending",GRAY)
    arrow(a,(.5,.65),(.5,.60));box(a,(.08,.45),.84,.14,f'{len(old)} legacy cohort / contrast units\nInitial verified tables',LIGHTBLUE)
    arrow(a,(.5,.438),(.5,.397));box(a,(.08,.225),.84,.16,f'+ {len(newparent)} new contrasts\n({newparent.parent_study_id.nunique()} new parent studies)\n+ {len(completion)} Perumal LFQ discovery\ntables (existing parent)',PALE_GREEN)
    arrow(a,(.5,.213),(.5,.167));box(a,(.08,.035),.84,.12,f'{len(old)+len(new)} table / contrast units\nParent-aware integration;\nshared controls retained',LIGHTBLUE)
    b=fig.add_subplot(gs[1]);title(b,'B','Reported table depth\nand sample landscape')
    oldrows=old[['cohort_id','species','n_cases','n_controls','source_row_count','disease_subtype']].copy();oldrows['stage']='Legacy';oldrows=oldrows.rename(columns={'source_row_count':'rows'})
    nr=new[['cohort_id','species','n_cases','n_controls','extracted_protein_count','disease_subtype']].copy().rename(columns={'extracted_protein_count':'rows'});nr['stage']='Recovered'
    landscape=pd.concat([oldrows,nr],ignore_index=True);landscape['dog']=landscape.species.str.contains('Canis');landscape['rows']=pd.to_numeric(landscape.rows)
    landscape=landscape.sort_values(['dog','stage','rows'],ascending=[False,True,True]).reset_index(drop=True)
    for i,r in landscape.iterrows():
        color=BLUE if r.dog else TEAL;b.plot([1,r.rows],[i,i],color='#DADADA',lw=.8)
        b.scatter(r.rows,i,c=[color],s=25,marker='s'if r.stage=='Recovered'else'o',zorder=3)
        from gate3_3_display import COHORT_LABELS
        short=COHORT_LABELS[r.cohort_id]
        b.text(.98,i,f'{r.n_cases}/{r.n_controls}',transform=b.get_yaxis_transform(),ha='right',va='center',fontsize=6.4,color=DARK)
        landscape.loc[i,'display_label']=short
    b.set_xscale('log');b.set_xlim(.8,max(landscape.rows)*5.3);b.set_xticks([1,10,100,1000,10000]);b.set_yticks(range(len(landscape)),landscape.display_label,fontsize=6.6);b.invert_yaxis();b.set_xlabel('Reported input protein rows (log scale)');b.tick_params(axis='y',length=0)
    b.text(.98,1.02,'Case / comparator n',transform=b.transAxes,ha='right',fontsize=7,color=DARK)
    ndog=int(landscape.dog.sum());b.axhline(ndog-.5,color='#AEB8C2',lw=1,ls=(0,(4,3)))
    b.text(1.01,(ndog-1)/2,'Canine',transform=b.get_yaxis_transform(),rotation=90,va='center',color=BLUE)
    b.text(1.01,ndog+(len(landscape)-ndog-1)/2,'Human',transform=b.get_yaxis_transform(),rotation=90,va='center',color=TEAL)
    species=b.legend(handles=[Line2D([],[],marker='o',ls='',color=BLUE,label='Dog'),Line2D([],[],marker='o',ls='',color=TEAL,label='Human')],title='Species',loc='upper center',bbox_to_anchor=(-.12,-.12),ncol=2,fontsize=12,title_fontsize=12,handletextpad=.35,columnspacing=.8)
    b.add_artist(species)
    b.legend(handles=[Line2D([],[],marker='o',ls='',mfc='none',color=DARK,label='Initial curated stage'),Line2D([],[],marker='s',ls='',color=DARK,label='Bidirectional rescue stage')],title='Audit stage',loc='upper center',bbox_to_anchor=(.72,-.12),ncol=1,fontsize=12,title_fontsize=12,handletextpad=.35)
    foot(fig,f'{len(kcs)} canine KCS parent studies; {len(doggenes)} named strict non-Ig directional genes. Table depth reflects selected reporting, not a common detection limit.',.071)
    foot(fig,'Cohort / contrast units and database records are different denominators. CsA is a subset follow-up; shared controls are not counted as independent dogs.',.043)
    DATA[name]={'screen_counts':counts,'exclusion_reasons':reasons.to_dict(),'landscape':records(landscape),'dog_kcs_gene_keys':doggenes,'new_parents':sorted(newparent.parent_study_id.unique())}
    export(fig,name,'Figure 1. Evidence architecture. (A) Frozen search-record inventory and table-recovery stages. The search ledger contains database records, not independent cohorts. The transition to the 17 verified legacy units is a whitelist/table audit, not a reconstructed PRISMA full-text exclusion count. Eight newly recovered comparisons represent four new parent studies; three additional Perumal discovery tables reuse an existing parent. (B) Reported source-row counts on a logarithmic scale, with source-reported case/comparator sample sizes. Rows vary from selected 2DE spots and targeted lists to deep LC-MS/MS tables; counts cannot be interpreted as comparable assay sensitivity or independent sample totals.')


def consensus_core(d,subtype):return int(d[(d.scope_analysis.eq('bidirectional_only'))&d.subtype_group.eq(subtype)].directional_core.map(truth).sum())

def figure2():
    name=NAMES[1];con=load('data/processed/gate1_5/human_subtype_consensus.tsv');sen=load('data/processed/gate1_5/human_source_discrepancy_exclusion_sensitivity.tsv')
    mat=load('data/processed/gate1_5/canine_kcs_and_anchors_4state_matrix.tsv');master=load('data/processed/gate2/translational_triage_master.tsv').set_index('target_label')
    perm=load('data/processed/gate1_5/concordance_permutation_tests.tsv')
    genes=['ALB','HSPB1','KRT1','KRT5','LTF','LYZ','S100A12','MMP9','TF','SERPINA1','CFH','S100A8','S100A9','ANXA1','C3','LCN1','PRR4','OPRPN','LACRT','PIP']
    fig=plt.figure(figsize=(10.3,11.6));gs=fig.add_gridspec(3,1,height_ratios=[1.4,4.5,2.0],left=.10,right=.97,top=.94,bottom=.14,hspace=.78)
    a=fig.add_subplot(gs[0]);title(a,'A','Human replicated cores are sensitive to one parent study')
    subs=['A','B','C','ALL'];x=np.arange(4);v=[consensus_core(con,s)for s in subs];w=[consensus_core(sen,s)for s in subs]
    a.bar(x-.17,v,.32,color=BLUE,label='Primary bidirectional');a.bar(x+.17,w,.32,color=TEAL,hatch='///',label='Entire flagged parent excluded')
    for i,(u,z)in enumerate(zip(v,w)):
        a.text(i-.17,u+1,str(u),ha='center',fontsize=8);a.text(i+.17,z+1,str(z),ha='center',fontsize=8)
    a.set_xticks(x,['A: ADDE / SS','B: EDE / MGD','C: mixed / GVHD','All human']);a.set_ylim(0,max(v)*1.18);a.set_ylabel('≥2-parent core genes');a.legend(loc='upper left',ncol=2,fontsize=12,columnspacing=1.3,handletextpad=.5)
    b=fig.add_subplot(gs[1]);title(b,'B','Canine reports and human parent-level four-state evidence')
    b.set_xlim(-.5,7.5);b.set_ylim(len(genes)-.5,-.5);b.set_xticks(range(8),['Dog\nKCS','Dog\npost-CsA','ADDE','EDE','Mixed','ADDE','EDE','Mixed'],fontsize=8);b.xaxis.tick_top();b.set_title('Canine reports and human parent-level four-state evidence',loc='left',fontweight='bold',y=1.20,pad=12);b.texts[0].set_position((-.075,1.26));b.set_yticks(range(len(genes)),genes,fontsize=8);b.tick_params(length=0)
    b.spines[['left','bottom']].set_visible(False);display=[]
    for i,gene in enumerate(genes):
        r=master.loc[gene];dog=json.loads(r.dog_kcs_directions_json);csa=json.loads(r.post_csa_vs_kcs_directions_json)
        for j,ds in enumerate([dog,csa]):
            state='SIG_UP'if ds==['UP']else'SIG_DOWN'if ds==['DOWN']else'DISCORDANT'if len(ds)>1 else'NOT_REPORTED'
            b.add_patch(Rectangle((j-.48,i-.47),.96,.94,facecolor=STATE[state],edgecolor='white',lw=.5))
            b.text(j,i,'↑'if ds==['UP']else'↓'if ds==['DOWN']else'↕'if ds else'NR',ha='center',va='center',fontsize=9 if ds else 7,color=DARK)
        for j,(sense,sub)in enumerate([(PRIMARY,'A'),(PRIMARY,'B'),(PRIMARY,'C'),(SENS,'A'),(SENS,'B'),(SENS,'C')],2):
            rows=mat[mat.scope_analysis.eq('bidirectional_only')&mat.source_sensitivity.eq(sense)&mat.subtype_group.eq(sub)&mat.panel_label.eq(gene)]
            cols=['human_four_state','n_SIG_UP','n_SIG_DOWN','n_QUANTIFIED_NS','n_NOT_DETECTED_OR_NOT_REPORTED','n_PARENT_SIG_CONFLICT']
            if len(rows)==0:
                cc=con if sense==PRIMARY else sen
                cr=cc[cc.scope_analysis.eq('bidirectional_only')&cc.subtype_group.eq(sub)&cc.ortholog_key.eq(gene)]
                assert len(cr)==1,(gene,sense,sub,'canonical consensus missing')
                z=cr.iloc[0];direction=z.consensus_direction
                rr=pd.Series(dict(human_four_state='SIG_UP'if direction=='UP'else'SIG_DOWN'if direction=='DOWN'else'DISCORDANT'if direction=='DISCORDANT'else'QUANTIFIED_NS'if int(z.n_measured_ns)>0 else'NOT_DETECTED_OR_NOT_REPORTED',n_SIG_UP=z.n_sig_up,n_SIG_DOWN=z.n_sig_down,n_QUANTIFIED_NS=z.n_measured_ns,n_NOT_DETECTED_OR_NOT_REPORTED=z.n_not_reported,n_PARENT_SIG_CONFLICT=z.n_parent_conflict))
            else:
                rows=rows[cols].drop_duplicates();assert len(rows)==1,(gene,sense,sub,len(rows));rr=rows.iloc[0]
            state=rr.human_four_state;b.add_patch(Rectangle((j-.48,i-.47),.96,.94,facecolor=STATE.get(state,GRAY),edgecolor='white',lw=.5,hatch='///'if int(rr.n_PARENT_SIG_CONFLICT)>0 else None))
            text='/'.join(str(int(rr[c]))for c in ['n_SIG_UP','n_SIG_DOWN','n_QUANTIFIED_NS','n_NOT_DETECTED_OR_NOT_REPORTED'])
            b.text(j,i,text,ha='center',va='center',fontsize=7);display.append(dict(gene=gene,source_sensitivity=sense,subtype=sub,**rr.to_dict()))
    for j in [1.5,4.5]:b.axvline(j,color='#9C9C9C',lw=1)
    b.axhline(6.5,color='#8B8B8B',lw=.8)
    b.text(3,1.11,'Primary (All Bidirectional)',transform=b.get_xaxis_transform(),ha='center')
    b.text(6,1.11,'Sensitivity (No-IOVS)',transform=b.get_xaxis_transform(),ha='center')
    colors=[(PALE_RED,'UP'),(LIGHTBLUE,'DOWN'),(PALE_GOLD,'Discordant / Mixed'),(PALE_GREEN,'Quantified NS'),(GRAY,'Not reported (NR)')]
    handles=[Patch(facecolor=color,label=label)for color,label in colors]
    if any(int(r['n_PARENT_SIG_CONFLICT'])>0 for r in display):handles.append(Patch(facecolor='white',hatch='///',label='Within-parent conflict'))
    b.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,-.04),ncol=3,fontsize=12,handletextpad=.4,columnspacing=.8)
    b.text(.5,-.26,'Human cells: UP / DOWN / quantified NS / NR parent counts',transform=b.transAxes,ha='center')
    c=fig.add_subplot(gs[2]);title(c,'C','Overlap enrichment does not establish directional concordance')
    q=perm[perm.scope_analysis.eq('bidirectional_only')&perm.source_sensitivity.eq(PRIMARY)&perm.estimand.eq('all_reported_directional')].copy()
    q['order']=q.background.map({'U_union':0,'U_L1_baseline':1})*3+q.target_group.map({'A':0,'B':1,'C':2});q=q.sort_values('order');xx=np.arange(len(q))
    c.scatter(xx-.08,q.fdr_overlap_empirical.astype(float),s=36,color=BLUE,label='Overlap empirical BH q',zorder=3)
    c.scatter(xx+.08,pd.to_numeric(q.fdr_sign_empirical,errors='coerce'),s=34,marker='D',facecolors='none',edgecolors=RED,label='Sign-concordance empirical BH q',zorder=3)
    for i,(_,rr)in enumerate(q.iterrows()):
        value=float(rr.fdr_overlap_empirical);dy=-12 if value<.02 or value>.3 else 10
        tag(c.annotate(f"{value:.4f} (n={rr.overlap_n})",(i-.08,value),xytext=(0,dy),textcoords='offset points',ha='center',va='bottom'if dy>0 else'top',fontsize=12,color=BLUE),'F2C')
    c.set_yscale('log');c.set_ylim(.0007,3.0);c.axhline(.05,color='#8A8A8A',lw=.9,ls='--');c.text(.99,.05,'q = 0.05',transform=c.get_yaxis_transform(),ha='right',va='bottom',fontsize=12,color=DARK)
    c.set_xticks(xx,[f"{dict(A='ADDE',B='EDE',C='Mixed')[r.target_group]} /\n{'U union'if r.background=='U_union'else'L1 baseline'}"for r in q.itertuples()]);c.set_ylabel('BH-adjusted q');c.legend(loc='upper right',ncol=2,fontsize=12,bbox_to_anchor=(1,-.29))
    foot(fig,'A/B/C: ADDE–SS / EDE–MGD / mixed–GVHD. Core = ≥2 independent same-direction parents without opposite SIG evidence.',.071)
    foot(fig,'Panel C uses all reported directional genes, not replicated cores; frozen Gate1.5 U=3,040 or 131, B=10,000, global BH family=192.',.044)
    foot(fig,'Dog arrows are literature-reported relative directions; pooled / descriptive evidence is not upgraded to pairwise significance. NR is not unchanged.',.018)
    DATA[name]={'cores':dict(zip(subs,zip(v,w))),'human_four_state_cells':display,'permutation_rows':records(q),'canine_display_genes':genes}
    export(fig,name,'Figure 2. Human evidence robustness and canine context. (A) Same-direction, conflict-free ≥2-parent cores in bidirectional discovery evidence, before and after exclusion of the complete IOVS count-discrepancy parent. (B) Seven named canine KCS proteins and selected human anchors. Human cells show parent counts in the order SIG_UP/SIG_DOWN/QUANTIFIED_NS/NOT_DETECTED_OR_NOT_REPORTED; within-parent opposing SIG votes remain conflicts. Dog KCS and post-CsA arrows retain the source reporting quality and are not pairwise-significance labels. Colors are red for UP, blue for DOWN, amber for discordant/mixed, green for quantified NS and grey for NR. The upper headers distinguish Primary (All Bidirectional) and Sensitivity (No-IOVS). (C) Frozen all-reported-directional permutation estimand, with empirical global-BH overlap and sign-concordance q values. The significant overlap examples are not replicated-core or directional validation; all-reported directional sign q is ≥0.845877. The frozen cross-species permutation calculations preceded the subsequent Can f 1/OBP2B canonical-alias correction; its retrospective numerical impact was not recalculated.')


def figure3():
    name=NAMES[2];flux=js('data/processed/gate1_5/flux_and_leakage_decoupling.json')['flux_conditional_evidence']['Yogo2026'];g=load('data/processed/gate1_5/core_canine_gap_summary.tsv')
    fig=plt.figure(figsize=(10.5,9.0));gs=fig.add_gridspec(2,2,width_ratios=[1,1.45],height_ratios=[1,1],left=.08,right=.97,bottom=.20,top=.91,wspace=.68,hspace=.6)
    a=fig.add_subplot(gs[0,0]);title(a,'A','Concentration and wetting proxy diverge')
    values=[flux['observed_total_concentration']['ratio_of_group_means'],flux['STT_proxy']['ratio_of_group_means'],flux['total_protein_proxy']['product_of_mean_ratios']]
    a.bar(range(3),values,color=[BLUE,TEAL,RED],width=.6);a.axhline(1,color=DARK,lw=.8,ls='--');a.set_xticks(range(3),['Total protein\nconcentration','STT\nwetting','Product of\ngroup means'],fontsize=7);a.set_ylabel('KCS / healthy ratio');a.set_ylim(0,max(values)*1.2)
    for i,v in enumerate(values):a.text(i,v+.08,f'{v:.4f}',ha='center',fontsize=9)
    a.text(2.35,1.04,'Healthy reference = 1.0',ha='right',va='bottom',color=DARK)
    a2=fig.add_subplot(gs[1,0]);ratio=values[2];paper=flux['total_protein_proxy']['paper_descriptive_ratio'];threshold=flux['conditional_fraction_thresholds']['STT_times_concentration_scale_recalculated'];x=np.linspace(0,3,151)
    a2.plot(x,ratio*x,color=BLUE,lw=1.8,label=f'Recomputed scale {ratio:.4f}');a2.plot(x,paper*x,color=TEAL,ls='--',lw=1.5,label=f'Paper approximation {paper:.2f}')
    a2.axvspan(1,threshold,color=PALE_GOLD,alpha=.50,zorder=0)
    tag(a2.annotate('Paradox zone:\nrelative ↑ but\nproxy output < 1',xy=(1.25,.12),xytext=(1.75,.14),ha='left',va='bottom',color='#895D16',arrowprops={'arrowstyle':'->','lw':.6}),'F3_proxy')
    tag(a2.text(1.72,2.25,'Maintained/↑\nproxy output',ha='left',color=DARK),'F3_proxy')
    a2.axhline(1,color=DARK,lw=.8);a2.axvline(threshold,color=BLUE,ls=':',lw=.9);a2.set_xlim(0,3.8);a2.set_ylim(0,2.8);a2.set_xlabel('Hypothetical relative protein fraction fold F');a2.set_ylabel('Conditional F × total proxy scale')
    tag(a2.text(.04,1.04,f'Unity threshold\nF = {threshold:.4f}\nPaper scale: {1/paper:.4f}',transform=a2.transAxes,fontsize=8,bbox={'facecolor':'white','edgecolor':'none','alpha':.9},va='bottom'),'F3_proxy');a2.legend(loc='upper left',bbox_to_anchor=(0,-.22),fontsize=12)
    b=fig.add_subplot(gs[:,1]);title(b,'B','Unreported canine cores and structural uncertainty')
    gg=g[g.scope_analysis.eq('bidirectional_only')].copy();order=[]
    for sense in [PRIMARY,SENS]:
        for core in ['directional_core','high_robustness_core']:
            for sub in ['A','B','C','ALL']:order.append(gg[gg.source_sensitivity.eq(sense)&gg.core_level.eq(core)&gg.subtype_group.eq(sub)].iloc[0])
    positions=[i+1 if i<8 else i+2.5 for i in range(len(order))]
    for i,r in zip(positions,order):
        n=int(r.core_gene_denominator);emp=int(r.n_empirical_gap);struct=int(r.n_structural_gap_among_empirical);unknown=int(r.n_unknown_structural_among_empirical)
        if not n:
            b.barh(i,1,color='#F5F5F5',hatch='////',edgecolor='#BBBBBB',height=.66,lw=.4);txt='No core (NA)'
        else:
            vals=[n-emp,emp-struct-unknown,struct,unknown];left=0
            for v,c in zip(vals,[PALE_GREEN,GRAY,PALE_RED,PALE_GOLD]):b.barh(i,v/n,left=left,color=c,edgecolor='white',height=.66,lw=.4);left+=v/n
            txt=f'n={n}; gap {emp}/{n}; S {struct}/{emp}'if emp else f'n={n}; gap 0/{n}; S NA'
        b.text(1.025,i,txt,ha='left',va='center',fontsize=6.7)
    labels=[f"{dict(A='ADDE',B='EDE',C='Mixed',ALL='All DED')[r.subtype_group]} {'≥2'if r.core_level=='directional_core'else'≥3'}"for r in order];b.set_yticks(positions,labels);b.set_ylim(18.2,-.8);b.set_xlim(0,1.70);b.set_xticks([0,.5,1],['0','50','100']);b.set_xlabel('Share of human core (%)');b.tick_params(axis='y',length=0)
    for y in [4.5,9,14]:b.axhline(y,color='#BBBBBB',lw=.7)
    handles=[Patch(facecolor=c,label=l)for c,l in [(PALE_GREEN,'KCS reported'),(GRAY,'Gap: verified 1:1'),(PALE_RED,'Gap: structural risk'),(PALE_GOLD,'Gap: unknown structure')]]
    handles.append(Patch(facecolor='#F5F5F5',hatch='////',edgecolor='#BBBBBB',label='No replicated core (NA)'))
    b.legend(handles=handles,loc='upper center',bbox_to_anchor=(.38,-.10),ncol=2,fontsize=12,columnspacing=.7)
    for y,label in [(0,'Primary (All Bidirectional)'),(9.4,'Sensitivity (No-IOVS)')]:
        tag(b.text(.02,y,label,transform=b.get_yaxis_transform(),ha='left',va='center',fontweight='bold'),'F3_groups')
    foot(fig,'A: STT is strip wetting, not volumetric flow; the product of group means is not an individual or protein-specific secretion flux.',.067)
    foot(fig,'B: P = primary; E = entire IOVS parent excluded. Gap = not reported in canine KCS; right-hand S count = structural risk among empirical gaps.',.040)
    foot(fig,'Non-1:1/family/reference-annotation gaps do not establish evolutionary loss. No-core denominators are NA, never zero-percent evidence.',.014)
    DATA[name]={'Yogo':flux,'gap_rows':records(pd.DataFrame(order))}
    export(fig,name,'Figure 3. Concentration–wetting decoupling and canine evidence gaps. (A) Source-reported group-mean concentration and STT ratios, their product, and a conditional algebraic fraction-fold illustration. Recalculation from rounded source means gives 0.629504, while the paper reports approximately 0.64; both are retained. Reciprocal thresholds are 1.588551 and 1.5625, respectively. These are symbolic conditions, not measured protein-specific fold changes or secretion deficits. The shaded paradox zone lies between an unchanged relative fraction and the recalculated unity threshold. (B) Human ≥2- and ≥3-parent cores in Primary (All Bidirectional) and Sensitivity (No-IOVS); hatched rows denote no replicated core (NA). Bars use the complete core denominator; empirical gaps are subdivided by verified 1:1, structural-risk and unknown structural status. Right labels expose both core and empirical-gap denominators. Structural risk includes non-1:1/family/annotation-reference categories and is not proof of biological absence.')


def figure4():
    name=NAMES[3];seq=load('data/processed/gate2/sequence_epitope_conservation_summary.tsv');translation=js('data/processed/gate2/clinical_translation_summary.json');sens=load('data/processed/gate2/target_risk_threshold_sensitivity.tsv')
    m=seq[seq.primary_sequence_comparison.map(truth)&seq.formal_ortholog_pair.map(truth)&seq.mature_boundary_evaluable.map(truth)].copy();m['mature_chain_identity_pct']=pd.to_numeric(m.mature_chain_identity_pct);m=m.sort_values('mature_chain_identity_pct')
    fig=plt.figure(figsize=(10.5,8.8));gs=fig.add_gridspec(2,2,width_ratios=[1.25,1],height_ratios=[1,1],left=.1,right=.97,bottom=.23,top=.90,wspace=.56,hspace=1.65)
    a=fig.add_subplot(gs[:,0]);title(a,'A','Full / mature / candidate-surface\nconservation in evaluable formal pairs')
    for i,r in enumerate(m.itertuples()):
        vv=[num(r.full_length_identity_pct),num(r.mature_chain_identity_pct),num(r.surface_region_identity_pct)];a.plot([min(vv),max(vv)],[i,i],color='#BFBFBF',lw=1)
        for value,marker,col in zip(vv,['o','s','D'],[DARK,BLUE,TEAL]):a.scatter(value,i,marker=marker,s=27,color=col,zorder=3)
        a.text(103,i,f'{vv[1]:.1f} / {vv[2]:.1f} ({vv[2]-vv[1]:+.1f})',va='center',fontsize=7,color=DARK)
    a.set_yticks(range(len(m)),[str(v)+'*'if str(v)=='DMBT1'else str(v)for v in m.target_label]);a.set_xlim(25,158);a.set_xticks([30,50,70,90,100]);a.set_xlabel('Alignment identity (%)');a.invert_yaxis();a.set_ylim(len(m)-.6,-1.1);a.axvline(80,color=GRAY,ls='--',lw=.8);a.text(.52,.955,'Mature / Surface (Δ pp)',transform=a.transAxes,color=DARK)
    a.text(80,-1.02,'80% static\nbaseline',rotation=0,ha='center',va='top',color=DARK)
    a.text(0,-.10,'*1 of 2 formal pairs evaluable',transform=a.transAxes,color=DARK);a.spines['bottom'].set_bounds(30,100)
    a.legend(handles=[Line2D([],[],ls='',marker=mk,color=c,label=l)for mk,c,l in [('o',DARK,'Full length'),('s',BLUE,'Verified mature precursor'),('D',TEAL,'Parker/Emini candidate centers')]],loc='upper left',bbox_to_anchor=(-.08,-.19),fontsize=7)
    b=fig.add_subplot(gs[0,1]);title(b,'B','Static LOW versus\nmature / context evidence');b.texts[0].set_x(-.14)
    audit=translation['static_identity_low_audit'][PT];n=audit['n_static_low'];left=0
    for risk in ['LOW','MODERATE','HIGH','NA']:
        v=audit['sequence_risk_counts'][risk]
        if v:b.barh(0,v,left=left,color=RISK[risk],edgecolor='white',height=.52);b.text(left+v/2,0,str(v),ha='center',va='center',fontsize=9);left+=v
    left=0
    for cat,color in [('CAT2',LIGHTBLUE),('CAT3','#C7D2DC')]:
        v=audit['context_category_counts'][cat];b.barh(1,v,left=left,color=color,edgecolor='white',height=.52);b.text(left+v/2,1,f'{cat}: {v}',ha='center',va='center',fontsize=8);left+=v
    b.set_yticks([0,1],['Mature /\nsurface risk','Biological\ncontext']);b.set_xlim(0,n);b.set_xticks([0,6,12,18]);b.set_xlabel('Targets above project-defined\n80% full-length baseline');b.set_ylim(1.7,-.8)
    risklegend=b.legend(handles=[Patch(facecolor=RISK[r],label=r)for r in ['LOW','MODERATE','HIGH','NA']],title='Sequence risk',ncol=2,fontsize=12,title_fontsize=12,loc='upper center',bbox_to_anchor=(.5,-.33));b.add_artist(risklegend)
    b.legend(handles=[Patch(facecolor=LIGHTBLUE,label='CAT2'),Patch(facecolor='#C7D2DC',label='CAT3')],title='Biological context',ncol=2,fontsize=12,title_fontsize=12,loc='upper center',bbox_to_anchor=(.5,-.84))
    c=fig.add_subplot(gs[1,1]);title(c,'C','Class changes under\n±5 pp shifts');c.texts[0].set_x(-.14)
    change=[];labels=[]
    for track in [PT,ST]:
        d=sens[sens.analysis_track.eq(track)];base=d[d.offset_pp.eq(0)].set_index('target_label')
        for col,label in [('sequence_only_target_risk','Sequence'),('context_policy_target_risk','Context')]:
            vals=[]
            for off in [-5,5]:
                dd=d[d.offset_pp.eq(off)].set_index('target_label');v=int((dd[col]!=base[col]).sum());vals.append(v);change.append(dict(track=track,risk_axis=col,offset_pp=off,changed_targets=v,denominator=len(base)))
            labels.append(f"{'Primary'if track==PT else'No-IOVS'}: {label}");y=len(labels)-1
            c.barh(y-.15,vals[0],height=.27,color=BLUE);c.barh(y+.15,vals[1],height=.27,color=TEAL)
            c.text(vals[0]+.12,y-.15,str(vals[0]),va='center',fontsize=8);c.text(vals[1]+.12,y+.15,str(vals[1]),va='center',fontsize=8)
    c.set_yticks(range(len(labels)),labels);c.invert_yaxis();c.set_xlim(0,max(x['changed_targets']for x in change)+1.4);c.set_xticks(range(6));c.set_xlabel('Targets changing class\nversus baseline / 41');c.legend(handles=[Patch(facecolor=BLUE,label='−5 percentage points'),Patch(facecolor=TEAL,label='+5 percentage points')],loc='upper left',bbox_to_anchor=(-.1,-.55),fontsize=7)
    foot(fig,f'A: {len(m)} evaluable primary formal pairs only. Additional missing mature boundaries remain NA; formal 1:many targets retain every gene pair.',.069)
    foot(fig,'Candidate regions are deterministic physicochemical proxies, not experimentally mapped commercial-antibody epitopes. NA is unassessed, not HIGH.',.043)
    foot(fig,'Static LOW is a project comparator, not the 2025 paper’s clinical cutoff. Percent cutoffs shift ±5 pp; 15mer internal identity cutoff remains 80%.',.017)
    DATA[name]={'mature_pairs':records(m),'static_low_audit':audit,'threshold_changes':change}
    export(fig,name,'Figure 4. Mature-precursor and candidate-surface sequence conservation versus a static comparator. (A) All nine primary formal human–dog pairs with verified mature boundaries. Identity denominators include every global-alignment column; surface conservation uses predicted human candidate-center residues and counts aligned canine deletions as mismatches. Unevaluable boundaries are excluded from this evaluable-only panel and remain NA in target-level aggregation. DMBT1* denotes one of two formal pairs evaluable for mature boundaries; the numeric column gives mature/surface identity and their difference in percentage points. (B) The 18 project-defined full-length-identity LOW targets resolve to 1 LOW, 2 MODERATE and 15 NA under mature/region criteria; context classes comprise 4 CAT2 and 14 CAT3. NA is neither proven compatibility nor failure. (C) Target-level class changes under prespecified ±5-percentage-point shifts, with the 15mer internal-identity definition fixed at 80%. The predictor scales, thresholds and missingness rules are screening conventions, not assay-validation evidence.')


def figure5():
    name=NAMES[4];d=load('data/processed/gate2/translational_triage_master.tsv');translation=js('data/processed/gate2/clinical_translation_summary.json')
    pre=PT+'__';sen=ST+'__';d['cat']=d[pre+'category'];d=d.sort_values(['cat','target_label']).reset_index(drop=True)
    fig=plt.figure(figsize=(11.6,14.0));gs=fig.add_gridspec(2,1,height_ratios=[.7,8],left=.30,right=.98,bottom=.12,top=.94,hspace=.45)
    a=fig.add_subplot(gs[0]);title(a,'A','Context triage across 41 targets (CAT1 = 0)')
    counts=d['cat'].value_counts();left=0;catcols={'CAT1':PALE_GREEN,'CAT2':LIGHTBLUE,'CAT3':GRAY,'CAT4':PALE_GOLD,'CAT5':PALE_RED}
    for cat in ['CAT1','CAT2','CAT3','CAT4','CAT5']:
        v=int(counts.get(cat,0))
        if v:a.barh(0,v,left=left,color=catcols[cat],edgecolor='white',height=.65);a.text(left+v/2,0,f'{cat}\n{v}',ha='center',va='center',fontsize=12,rotation=90 if v<=2 else 0);left+=v
    a.set_xlim(0,len(d));a.set_xticks([]);a.set_yticks([]);a.spines[['left','bottom']].set_visible(False)
    b=fig.add_subplot(gs[1]);title(b,'B','Empirical, biological and sequence evidence are separate axes')
    cols=['KCS\nreport','Post-CsA\nreport','Human\nPrimary','Human\nNo-IOVS','Core ≥2\nPrimary','Core ≥2\nNo-IOVS','Sequence\nrisk','Context\npolicy','Naming /\nIg policy','Annot.\ngap']
    b.set_xlim(-.5,len(cols)-.5);b.set_ylim(len(d)-.5,-.5);b.set_xticks(range(len(cols)),cols,fontsize=7);b.xaxis.tick_top()
    for t in b.get_xticklabels():tag(t,'F5_headers')
    b.set_title('Empirical, biological and sequence evidence are separate axes',loc='left',fontweight='bold',y=1.065,pad=12);b.texts[0].set_position((-.075,1.10));b.set_yticks(range(len(d)),['NCL (Nucleolin)'if v=='NUCLEOLIN'else v for v in d.panel_label],fontsize=12);b.tick_params(length=0);b.spines[['left','bottom']].set_visible(False)
    displayed=[]
    for i,r in d.iterrows():
        dog=json.loads(r.dog_kcs_directions_json);csa=json.loads(r.post_csa_vs_kcs_directions_json)
        cells=[]
        for ds in [dog,csa]:cells.append(('↑'if ds==['UP']else'↓'if ds==['DOWN']else'↕'if ds else'NR',PALE_RED if ds==['UP']else LIGHTBLUE if ds==['DOWN']else GRAY))
        for prefix in [pre,sen]:
            if r.target_label == 'IgG':
                cells.append(('FAM',PALE_GOLD));continue
            direction=r[prefix+'human_direction'];ns=int(r[prefix+'n_measured_ns']);text='↑'if direction=='UP'else'↓'if direction=='DOWN'else'MIX'if direction=='DISCORDANT'else'NS'if ns else'NR';color=PALE_RED if text=='↑'else LIGHTBLUE if text=='↓'else PALE_GOLD if text=='MIX'else PALE_GREEN if text=='NS'else GRAY;cells.append((text,color))
        for prefix in [pre,sen]:cells.append(('YES',PALE_GREEN)if truth(r[prefix+'directional_core'])else('—','#F5F5F5'))
        for axis in ['sequence_only_target_risk','context_policy_target_risk']:
            risk=r[pre+axis];cells.append(('Mod'if risk=='MODERATE'else risk,RISK.get(risk,GRAY)))
        naming=r['cat']=='CAT4';gap=r['cat']=='CAT5';cells.append(('FLAG',PALE_GOLD)if naming else('—','#F5F5F5'));cells.append(('FLAG',PALE_RED)if gap else('Multi',GRAY)if r.target_label=='IgG'else('?',GRAY)if not truth(r.formalOrthologExists)else('—','#F5F5F5'))
        for j,(label,color)in enumerate(cells):b.add_patch(Rectangle((j-.48,i-.47),.96,.94,facecolor=color,edgecolor='white',lw=.5));tag(b.text(j,i,label,ha='center',va='center',fontsize=12),'F5_cells')
        if dog:b.plot(-.36,i,marker='o',ms=3.5,color=BLUE,clip_on=False)
        if i>0 and r['cat']!=d.iloc[i-1]['cat']:b.axhline(i-.5,color='#555555',lw=1.3)
        displayed.append(dict(target=r.target_label,panel_label=r.panel_label,category=r['cat'],cells=[v[0]for v in cells]))
    for xx in [1.5,5.5,7.5]:b.axvline(xx,color='#8B8B8B',lw=.9)
    for cat,group in d.groupby('cat',sort=False):
        lo=int(group.index.min());hi=int(group.index.max());color=catcols[cat]
        b.add_patch(Rectangle((-.245,lo-.5),.022,hi-lo+1,transform=b.get_yaxis_transform(),facecolor=color,edgecolor='#777777',lw=.6,clip_on=False))
        b.text(-.38,(lo+hi)/2,(f'{cat} ({len(group)})'if len(group)<=2 else f'{cat}\n({len(group)})'),transform=b.get_yaxis_transform(),rotation=0,ha='left',va='center',fontweight='bold',clip_on=False)
    handles=[Line2D([],[],marker='o',ls='',color=BLUE,label='Canine KCS reported'),Patch(facecolor=PALE_RED,label='↑ / High / Flag'),Patch(facecolor=LIGHTBLUE,label='↓'),Patch(facecolor=PALE_GOLD,label='Mix / Mod (Moderate) / Naming flag'),Patch(facecolor=PALE_GREEN,label='Core ≥2 / Low'),Patch(facecolor=GRAY,label='NA / NR / —')]
    b.legend(handles=handles,loc='upper center',bbox_to_anchor=(.35,-.035),ncol=2,fontsize=12,columnspacing=1,handletextpad=.4)
    foot(fig,'Blue dot = canine KCS literature report. Dog arrows are qualitative pooled / spot directions; NR is not measured unchanged.',.098)
    foot(fig,'CAT2: discordance / heterogeneity or flux interpretability; CAT3: human signal, KCS unreported; CAT4: naming / Ig policy; CAT5: reference annotation gap.',.073)
    foot(fig,'Context HIGH can reflect CAT4/5 policy while sequence risk is NA. MIX = human heterogeneity; FAM = descriptive Ig family, not canonical consensus.',.048)
    foot(fig,'Can f 1 and OBP2B currently resolve to the same canine gene / primary protein. Earlier presumed paralogy is not asserted. No assay is clinically validated.',.023)
    DATA[name]={'category_counts':{c:int(counts.get(c,0))for c in ['CAT1','CAT2','CAT3','CAT4','CAT5']},'matrix':displayed,'selected_source_columns':records(d,['target_label','panel_label','cat','dog_kcs_directions_json','post_csa_vs_kcs_directions_json',pre+'human_direction',sen+'human_direction',pre+'directional_core',sen+'directional_core',pre+'sequence_only_target_risk',pre+'context_policy_target_risk','canine_name_relationship'])}
    export(fig,name,'Figure 5. Translational triage landscape for all 41 targets, including descriptive IgG. (A) Context-category counts: CAT1/CAT2/CAT3/CAT4/CAT5 = 0/7/30/2/2. (B) Separate axes retain canine KCS and post-CsA reports, human direction and ≥2-parent replication in both source tracks, primary-formal sequence risk, context-policy risk, naming/Ig policy and annotation gaps. A blue dot denotes a KCS report. NA is preserved and is not equated with HIGH; CAT4/5 can trigger a separate context-policy HIGH. MIX retains human heterogeneity. Lack of a canine report is an empirical evidence gap, not nonexpression. Can f 1/OBP2B is interpreted under the corrected same-gene/alias evidence; IgG remains multilocus descriptive evidence. Mod = Moderate risk. Annot. = annotation. Multi = multilocus Ig family; a single-locus annotation gap is not applicable. NCL (Nucleolin) is a display alias for the frozen NUCLEOLIN label. No panel demonstrates diagnostic, therapeutic or commercial-assay validation.')


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    for f in [figure1,figure2,figure3,figure4,figure5]:f()
    (OUT/'gate3_figure_source_data.json').write_text(json.dumps(clean(DATA),ensure_ascii=False,indent=2,sort_keys=True,allow_nan=False)+'\n')
    (OUT/'gate3_figure_legends.json').write_text(json.dumps(LEGENDS,ensure_ascii=False,indent=2)+'\n')
    provenance=dict(sources=SOURCES,figures=FIGURES,source_data='gate3_figure_source_data.json',rendering='Matplotlib Agg, 300 dpi PNG and 600 dpi TIFF LZW; vector PDF with embedded TrueType text; no external numerical input',rules=['No historical source or manifest modified','NA preserved as literal category; no NaN != NaN change counts','Human parents and repeated controls not treated as independent cohorts','Frozen all-reported-directional q is distinct from replicated-core estimand','Gate2 alias correction does not retroactively revalidate frozen Gate1.5 permutation mappings'])
    (OUT/'gate3_figure_provenance.json').write_text(json.dumps(clean(provenance),ensure_ascii=False,indent=2,sort_keys=True,allow_nan=False)+'\n')
    (OUT/'gate3_4_text_geometry.json').write_text(json.dumps(RESULTS,ensure_ascii=False,indent=2)+'\n')
    (OUT/'gate3_4_visible_text.json').write_text(json.dumps(FIGURE_TEXT,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({n:FIGURES[n]['outputs']for n in NAMES},sort_keys=True))

if __name__=='__main__':main()
