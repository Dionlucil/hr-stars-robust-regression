import json,re
LINK="github.com/Dionlucil/hr-stars-robust-regression"
p1="""Part 1 of 4. Four giant stars and one regression line.

The cluster CYG OB1 has 47 stars with their log surface temperature and log light intensity (Rousseeuw and Leroy, 1987). Hotter stars on the main band are brighter, so a line through the cloud should slope upward.

Ordinary least squares gives a slope of -0.41. Four cool, very bright giants sit far from the rest, and I wanted to know how much they decide that number.

I fitted four kinds of line and bootstrapped each one. Method next.

#DataScience #Statistics #Python #MachineLearning"""
p2="""Part 2 of 4. Method and equations.

Least squares minimises the sum of squared residuals. Leverage h_i = 1/n + (x_i - mean)^2 / sum of squares, and Cook's distance D_i = r_i^2 / (p s^2) x h_i / (1 - h_i)^2 shows how much one star moves the fit.

Three alternatives: a Huber M-estimator (quadratic loss up to c = 1.345 scale units, linear beyond, solved by reweighting), Theil-Sen (the median of all pairwise slopes) and least trimmed squares (fit the best half of the stars).

Then 2,000 bootstrap resamples of the 47 stars, 400 for LTS.

#Statistics #DataScience #Python"""
p3="""Part 3 of 4. Same stars, four different lines.

The four giants, in red, have log temperature near 3.5 and leverage of about 0.19, against an average of 0.04. Star 34 has a Cook's distance of 0.41, where the usual flag is 4/n = 0.085.

Least squares and Huber follow the giants and slope slightly down. Theil-Sen and LTS follow the main band and slope up, at 1.73 and 4.34.

#DataVisualization #Statistics #DataScience"""
p4="""Part 4 of 4. Results.

Slope with all 47 stars, then with the 43 non-giants: OLS -0.41 then 2.05, Huber -0.43 then 2.35, Theil-Sen 1.73 then 2.79, LTS 4.34 then 4.61. The four giants flip the OLS sign. Huber moves as much as OLS because it downweights large residuals, not high-leverage points.

Bootstrap 95% interval: OLS -0.89 to 0.82, Theil-Sen 0.01 to 3.18.

Caveats: one cluster of 47 stars, giants are real stars and not errors, the cut at log Te 3.6 came from the plot, and LTS is unstable on small samples.

Notebook, README and cards: """+LINK+"""

#DataScience #Statistics #Python"""
x=["Part 1 of 4. 47 stars of the cluster CYG OB1, log light against log temperature. Least squares gives slope -0.41, yet the main band slopes upward. Four giant stars sit far away. How much do they decide the line? #DataScience #Statistics",
"Part 2 of 4. Fit OLS, Huber (c=1.345), Theil-Sen (median of pairwise slopes) and least trimmed squares. Leverage h_i and Cook's D_i show influence. Then 2,000 bootstrap resamples. #Statistics #Python",
"Part 3 of 4. The 4 giants have leverage about 0.19 vs an average of 0.04, and star 34 has Cook's D 0.41 (flag 4/n = 0.085). OLS and Huber follow them. Theil-Sen and LTS follow the main band. #DataVisualization #Statistics",
"Part 4 of 4. Slope with 47 stars vs 43 without giants: OLS -0.41 vs 2.05, Theil-Sen 1.73 vs 2.79, LTS 4.34 vs 4.61. Huber moves as much as OLS. "+LINK+" #Statistics"]
th=["Part 1 of 4. Four giant stars and one regression line. The cluster CYG OB1 has 47 stars with log temperature and log light intensity. The main band slopes upward, but ordinary least squares gives -0.41 because four cool, very bright giants sit far from the rest. I wanted to know how much they decide the fit.",
"Part 2 of 4. I fitted four lines: ordinary least squares, a Huber M-estimator, Theil-Sen (the median of all pairwise slopes) and least trimmed squares. Leverage and Cook's distance measure how much each star moves the fit, and 2,000 bootstrap resamples of the stars give an interval for each slope.",
"Part 3 of 4. The four giants have leverage of about 0.19 against an average of 0.04, and star 34 has a Cook's distance of 0.41 where the usual flag is 0.085. Least squares and Huber follow the giants. Theil-Sen and least trimmed squares follow the main band.",
"Part 4 of 4. Slope with all 47 stars vs the 43 non-giants: OLS -0.41 vs 2.05, Theil-Sen 1.73 vs 2.79, LTS 4.34 vs 4.61. Huber moves as much as OLS. One cluster, giants are real stars, and LTS is unstable on small samples. Notebook: "+LINK]
li=[p1,p2,p3,p4]
json.dump({str(i+1):{"li":li[i],"x":x[i],"th":th[i],"ig":li[i]} for i in range(4)},open("posts.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
for i in range(4): print(i+1,"x",len(re.sub(r"github\.com\S+","x"*23,x[i])),"th",len(th[i]),"li",len(li[i]))
body=[re.sub(r"\n\n#.*$","",t,flags=re.S) for t in li]
body=[re.sub(r"^Part \d of 4\. ","",t) for t in body]
body[3]=body[3].split("\n\nNotebook, README")[0].replace("Results.\n\n","")
body[1]=body[1].replace("Method and equations.\n\n","")
body[0]=body[0].replace("Four giant stars and one regression line.\n\n","")
open("README.md","w",encoding="utf-8").write("# Four giant stars and one regression line\n\n"+"\n\n".join(["## "+h+"\n\n"+b for h,b in zip(["Question and data","Method","Same stars, four lines","Results"],body)])
+"\n\nTables: `slope_shift.csv`, `bootstrap_slopes.csv`.\n\n## Files\n\n- `hr_stars_robust.ipynb` notebook with equations and all outputs\n- `build.py` builds the notebook, `cards.py` draws the cards, `posts.py` writes the post text\n- `data/starsCYG.csv`\n- `figures/`, `cards/`\n\nRun: `python build.py`, then `python -m jupyter nbconvert --to notebook --execute --inplace hr_stars_robust.ipynb` (the bootstrap takes several minutes).\n\n## Data\n\n47 stars of the cluster CYG OB1: log effective surface temperature (log.Te) and log light intensity (log.light). Rousseeuw and Leroy, Robust Regression and Outlier Detection, Wiley 1987. Copy used: robustbase::starsCYG from Rdatasets, https://vincentarelbundock.github.io/Rdatasets/\n")
