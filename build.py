import nbformat as nbf
nb=nbf.v4.new_notebook(); C=[]
M=lambda s:C.append(nbf.v4.new_markdown_cell(s)); P=lambda s:C.append(nbf.v4.new_code_cell(s))
M("""# Stars in the Hertzsprung-Russell diagram: how much do four giants move a regression line?
Data: 47 stars of the cluster CYG OB1, log effective surface temperature and log light intensity (Rousseeuw and Leroy, Robust Regression and Outlier Detection, 1987), via the Rdatasets copy of robustbase::starsCYG, https://vincentarelbundock.github.io/Rdatasets/""")
P("""import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
d=pd.read_csv("data/starsCYG.csv"); x=d["log.Te"].to_numpy(); y=d["log.light"].to_numpy(); n=len(x)
print(n,"stars; log Te from %.2f to %.2f; log light from %.2f to %.2f"%(x.min(),x.max(),y.min(),y.max()))
plt.figure(figsize=(6,4)); plt.scatter(x,y); plt.xlabel("log Te"); plt.ylabel("log light"); plt.gca().invert_xaxis(); plt.show()""")
M(r"""## 1. Ordinary least squares and its influence
Model $y_i=\beta_0+\beta_1x_i+\varepsilon_i$. Least squares minimises $\sum_i r_i^2$ with $r_i=y_i-\beta_0-\beta_1x_i$, giving $\hat\beta_1=\dfrac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}$.
Leverage is the diagonal of the hat matrix, $h_i=\dfrac1n+\dfrac{(x_i-\bar x)^2}{\sum(x_j-\bar x)^2}$, and Cook's distance is $D_i=\dfrac{r_i^2}{p\,s^2}\dfrac{h_i}{(1-h_i)^2}$ with $p=2$ and $s^2=\sum r^2/(n-p)$.""")
P("""X=np.c_[np.ones(n),x]
def ols(X,y): return np.linalg.lstsq(X,y,rcond=None)[0]
b=ols(X,y); r=y-X@b; s2=(r**2).sum()/(n-2)
h=1/n+(x-x.mean())**2/((x-x.mean())**2).sum(); D=r**2/(2*s2)*h/(1-h)**2
print("OLS intercept %.2f slope %.2f  R2 %.3f"%(b[0],b[1],1-(r**2).sum()/((y-y.mean())**2).sum()))
se=np.sqrt(s2/((x-x.mean())**2).sum()); t=b[1]/se; print("slope se %.2f, t %.2f, two-sided p %.2f"%(se,t,2*stats.t.sf(abs(t),n-2)))
o=np.argsort(-D)[:6]; print("largest Cook's distance (4/n = %.3f):"%(4/n))
print(pd.DataFrame({"star":d.rownames.to_numpy()[o],"logTe":x[o],"loglight":y[o],"leverage":h[o].round(3),"cook":D[o].round(3)}).to_string(index=False))
giants=np.where(x<3.6)[0]; print("stars with log Te below 3.6:",len(giants),"star ids",list(d.rownames.to_numpy()[giants]))""")
M(r"""## 2. Four ways to fit the line
- **OLS**, as above.
- **Huber M-estimator**: minimise $\sum\rho(r_i/\hat\sigma)$ with $\rho(u)=u^2/2$ for $|u|\le c$ and $c|u|-c^2/2$ otherwise, $c=1.345$, by iteratively reweighted least squares with weights $w_i=\min(1,c/|u_i|)$ and scale $\hat\sigma=\mathrm{MAD}/0.6745$.
- **Theil-Sen**: the median of all pairwise slopes $(y_j-y_i)/(x_j-x_i)$.
- **Least trimmed squares**: minimise the sum of the $h=\lfloor n/2\rfloor+\lfloor (p+1)/2\rfloor$ smallest squared residuals, searched from many random two-point starts and refined by concentration steps.""")
P("""def huber(X,y,c=1.345,it=200):
    b=ols(X,y)
    for _ in range(it):
        r=y-X@b; sg=np.median(np.abs(r-np.median(r)))/0.6745; u=np.abs(r)/sg
        w=np.where(u<=c,1,c/np.maximum(u,1e-12)); sw=np.sqrt(w); bn=np.linalg.lstsq(X*sw[:,None],y*sw,rcond=None)[0]
        if np.max(np.abs(bn-b))<1e-10: b=bn; break
        b=bn
    return b
def lts(X,y,starts=3000,seed=0):
    rng=np.random.default_rng(seed); n=len(y); hh=n//2+(X.shape[1]+1)//2; best=(np.inf,None)
    for _ in range(starts):
        i=rng.choice(n,2,replace=False)
        if X[i[0],1]==X[i[1],1]: continue
        bb=np.linalg.solve(X[i],y[i])
        for _ in range(10):
            idx=np.argsort((y-X@bb)**2)[:hh]; bb=ols(X[idx],y[idx])
        sc=np.sort((y-X@bb)**2)[:hh].sum()
        if sc<best[0]: best=(sc,bb)
    return best[1]
def fits(X,y):
    ts=stats.theilslopes(y,X[:,1]); return {"OLS":ols(X,y),"Huber":huber(X,y),"Theil-Sen":np.array([ts[1],ts[0]]),"LTS":lts(X,y)}
F=fits(X,y)
print(pd.DataFrame({k:v for k,v in F.items()},index=["intercept","slope"]).T.round(2).to_string())
xs=np.linspace(x.min()-.05,x.max()+.05,50); plt.figure(figsize=(7,4.5)); plt.scatter(x,y,c="k",s=15)
for k,v in F.items(): plt.plot(xs,v[0]+v[1]*xs,label=k)
plt.legend(); plt.gca().invert_xaxis(); plt.show()""")
M(r"""## 3. Remove the four giants
Refit every method on the 43 stars with log Te of 3.6 or more, so the fit sees only the main sequence band. This is a check on how far each method was pulled, not a claim that the giants are errors: they are real stars of a different class.""")
P("""keep=x>=3.6; F2=fits(X[keep],y[keep])
cmp=pd.DataFrame({"all 47":{k:v[1] for k,v in F.items()},"without 4 giants":{k:v[1] for k,v in F2.items()}}); cmp["shift"]=cmp["without 4 giants"]-cmp["all 47"]
print(cmp.round(2).to_string()); cmp.round(3).to_csv("slope_shift.csv")
print("OLS slope on the 43 stars: se %.2f"%np.sqrt(((y[keep]-X[keep]@F2["OLS"])**2).sum()/(keep.sum()-2)/((x[keep]-x[keep].mean())**2).sum()))""")
M(r"""## 4. Bootstrap uncertainty
Resample the 47 stars with replacement 2,000 times, refit, and report the 2.5% and 97.5% quantiles of each slope. The OLS, Huber and Theil-Sen fits are fast. LTS uses 300 starts per resample to keep the run short.""")
P("""rng=np.random.default_rng(42); B=2000; bs={"OLS":[],"Huber":[],"Theil-Sen":[]}; bl=[]
for i in range(B):
    ix=rng.integers(0,n,n)
    if np.ptp(x[ix])==0: continue
    Xi=X[ix]; yi=y[ix]; bs["OLS"].append(ols(Xi,yi)[1]); bs["Huber"].append(huber(Xi,yi)[1]); bs["Theil-Sen"].append(stats.theilslopes(yi,Xi[:,1])[0])
    if i<400: bl.append(lts(Xi,yi,300,i)[1])
bs["LTS (400 resamples)"]=bl
out=[]
for k,v in bs.items():
    v=np.array(v); out.append((k,np.median(v),np.percentile(v,2.5),np.percentile(v,97.5),(v>0).mean()))
R=pd.DataFrame(out,columns=["method","median slope","q2.5","q97.5","share positive"]).set_index("method"); print(R.round(2).to_string()); R.round(3).to_csv("bootstrap_slopes.csv")
plt.figure(figsize=(7,3.5))
for k,v in bs.items(): plt.hist(v,bins=60,alpha=.5,label=k,density=True)
plt.legend(); plt.xlabel("slope"); plt.show()""")
M("""## Limits
One cluster of 47 stars. Giants are real stars and the Hertzsprung-Russell diagram has structure that a single line cannot describe, so the point of the comparison is the sensitivity of the fit, not which line is true. The cut at log Te 3.6 was chosen by looking at the plot, so the 43-star results are descriptive. Bootstrap intervals for LTS use fewer resamples and starts, and LTS is known to be unstable on small samples, so its interval is rough. Hertzsprung-Russell data of this size cannot support claims about stars in general.""")
nb.cells=C; nbf.write(nb,"hr_stars_robust.ipynb")
