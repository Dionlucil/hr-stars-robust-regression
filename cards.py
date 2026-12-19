import os, numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open("../challenger-oring-logistic/cards.py",encoding="utf-8").read().split("d=pd.read_csv")[0]
src=src.replace("os.chdir(os.path.dirname(os.path.abspath(__file__))); ","")
a0=src.index('SRC="'); a1=src.index("\n",a0)
src=src[:a0]+'SRC="Data: stars of cluster CYG OB1 (Rousseeuw and Leroy, 1987), via Rdatasets robustbase::starsCYG"'+src[a1:]
exec(src)
os.makedirs("figures",exist_ok=True)
d=pd.read_csv("data/starsCYG.csv"); x=d["log.Te"].to_numpy(); y=d["log.light"].to_numpy()
F={"OLS (47 stars)":(6.79,-0.41),"Huber":(6.86,-0.43),"Theil-Sen":(-2.53,1.73),"LTS":(-14.16,4.34)}
COL={"OLS (47 stars)":OR,"Huber":"#e8a33d","Theil-Sen":"#2f8f6b","LTS":"#3d7ddb"}
f=card(1,"Four giant stars and one\nregression line","Does a line through 47 stars say the hotter the star, the brighter it is?")
for xx,big,small in [(65,"47","stars in the cluster\nCYG OB1"),(415,"4","giants with log Te\nbelow 3.6"),(765,"-0.41","slope of ordinary\nleast squares")]:
    T(f,xx,330,big,34,OR,"bold"); T(f,xx,420,small,16,INK)
a=axes(f,[0.1,0.14,0.82,0.36]); a.scatter(x,y,color=NAVY,s=45); a.invert_xaxis()
a.set_xlabel("log surface temperature",fontsize=14); a.set_ylabel("log light intensity",fontsize=14)
save(f,"card1_question")
f=card(2,"Method and equations","Four ways to fit the same line, then a bootstrap.")
def H(y_,s): T(f,65,y_,s,19.5,OR,"bold")
H(265,"Least squares, leverage and Cook's distance")
T(f,65,350,r"$h_i=\frac{1}{n}+\frac{(x_i-\bar x)^2}{\sum_j(x_j-\bar x)^2}\qquad D_i=\frac{r_i^2}{p\,s^2}\frac{h_i}{(1-h_i)^2}$",24)
H(450,"Huber loss, solved by reweighting")
T(f,65,535,r"$\rho(u)=u^2/2$ if $|u|\leq c$, else $c|u|-c^2/2$,   $c=1.345$",23)
H(630,"Theil-Sen: median of all pairwise slopes")
T(f,65,710,r"$\hat\beta_1=\mathrm{median}_{i<j}\ \frac{y_j-y_i}{x_j-x_i}$",25)
H(795,"Least trimmed squares")
T(f,65,875,r"$\min_\beta\ \sum_{i=1}^{h} r_{(i)}^2,\quad h=\lfloor n/2\rfloor+1$",25)
T(f,65,960,"Bootstrap: 2,000 resamples of the 47 stars (400 for LTS).",17)
save(f,"card2_equations")
f=card(3,"Same stars, four different lines","Log light against log temperature. Hot stars on the left.")
a=axes(f,[0.12,0.17,0.8,0.62]); keep=x>=3.6
a.scatter(x[keep],y[keep],color=NAVY,s=55,zorder=3); a.scatter(x[~keep],y[~keep],color="#c0392b",s=85,marker="D",zorder=3,label="4 giants")
xs=np.linspace(3.4,4.7,50)
for k,(c0,c1) in F.items(): a.plot(xs,c0+c1*xs,color=COL[k],lw=3,label=f"{k}, slope {c1:.2f}")
a.set_ylim(3.7,6.6); a.set_xlim(4.7,3.4); a.legend(frameon=False,fontsize=12.5,loc="upper center",ncol=1)
a.set_xlabel("log surface temperature",fontsize=14); a.set_ylabel("log light intensity",fontsize=14)
T(f,65,965,"OLS and Huber follow the giants. Theil-Sen and LTS follow the main band.",18)
save(f,"card3_chart")
f=card(4,"Results","Four giants flip the sign of the least squares slope.")
rows=[("Largest Cook's distance, star 34 (4/n = 0.085)","0.41"),("OLS slope, 47 stars / 43 without giants","-0.41 / 2.05"),("Huber slope, 47 / 43","-0.43 / 2.35"),("Theil-Sen slope, 47 / 43","1.73 / 2.79"),("LTS slope, 47 / 43","4.34 / 4.61"),("Bootstrap 95% interval, OLS","-0.89 to 0.82"),("Bootstrap 95% interval, Theil-Sen","0.01 to 3.18")]
for i,(lab,v) in enumerate(rows):
    T(f,65,270+56*i,lab,18); T(f,1015,270+56*i,v,19,NAVY,"bold","right")
T(f,65,700,"Theil-Sen and LTS move far less. Huber moves as much as OLS.",18,OR,"bold")
T(f,65,805,"Limits: 47 stars in one cluster. The giants are real stars, not\nerrors, and the cut at log Te 3.6 was chosen from the plot.\nLTS is unstable on small samples, its interval is rough.",16,GREY)
T(f,65,935,"github.com/Dionlucil/hr-stars-robust-regression",23,NAVY,"bold")
save(f,"card4_results")
fg=plt.figure(figsize=(7,4.5)); plt.scatter(x[keep],y[keep],c="k",s=15); plt.scatter(x[~keep],y[~keep],c="r",marker="D")
for k,(c0,c1) in F.items(): plt.plot(xs,c0+c1*xs,color=COL[k],label=k)
plt.gca().invert_xaxis(); plt.legend(); plt.xlabel("log Te"); plt.ylabel("log light"); fg.savefig("figures/four_fits.png",dpi=120,bbox_inches="tight")
