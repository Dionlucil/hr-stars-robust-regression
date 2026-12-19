# Four giant stars and one regression line

## Question and data

The cluster CYG OB1 has 47 stars with their log surface temperature and log light intensity (Rousseeuw and Leroy, 1987). Hotter stars on the main band are brighter, so a line through the cloud should slope upward.

Ordinary least squares gives a slope of -0.41. Four cool, very bright giants sit far from the rest, and I wanted to know how much they decide that number.

I fitted four kinds of line and bootstrapped each one. Method next.

## Method

Least squares minimises the sum of squared residuals. Leverage h_i = 1/n + (x_i - mean)^2 / sum of squares, and Cook's distance D_i = r_i^2 / (p s^2) x h_i / (1 - h_i)^2 shows how much one star moves the fit.

Three alternatives: a Huber M-estimator (quadratic loss up to c = 1.345 scale units, linear beyond, solved by reweighting), Theil-Sen (the median of all pairwise slopes) and least trimmed squares (fit the best half of the stars).

Then 2,000 bootstrap resamples of the 47 stars, 400 for LTS.

## Same stars, four lines

Same stars, four different lines.

The four giants, in red, have log temperature near 3.5 and leverage of about 0.19, against an average of 0.04. Star 34 has a Cook's distance of 0.41, where the usual flag is 4/n = 0.085.

Least squares and Huber follow the giants and slope slightly down. Theil-Sen and LTS follow the main band and slope up, at 1.73 and 4.34.

## Results

Slope with all 47 stars, then with the 43 non-giants: OLS -0.41 then 2.05, Huber -0.43 then 2.35, Theil-Sen 1.73 then 2.79, LTS 4.34 then 4.61. The four giants flip the OLS sign. Huber moves as much as OLS because it downweights large residuals, not high-leverage points.

Bootstrap 95% interval: OLS -0.89 to 0.82, Theil-Sen 0.01 to 3.18.

Caveats: one cluster of 47 stars, giants are real stars and not errors, the cut at log Te 3.6 came from the plot, and LTS is unstable on small samples.

Tables: `slope_shift.csv`, `bootstrap_slopes.csv`.

## Files

- `hr_stars_robust.ipynb` notebook with equations and all outputs
- `build.py` builds the notebook, `cards.py` draws the cards, `posts.py` writes the post text
- `data/starsCYG.csv`
- `figures/`, `cards/`

Run: `python build.py`, then `python -m jupyter nbconvert --to notebook --execute --inplace hr_stars_robust.ipynb` (the bootstrap takes several minutes).

## Data

47 stars of the cluster CYG OB1: log effective surface temperature (log.Te) and log light intensity (log.light). Rousseeuw and Leroy, Robust Regression and Outlier Detection, Wiley 1987. Copy used: robustbase::starsCYG from Rdatasets, https://vincentarelbundock.github.io/Rdatasets/
