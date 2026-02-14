prior_strep = 0.20
prior_no_strep = 0.80
lik_positive_given_strep = 0.85
lik_positive_given_no_strep= 0.02

total_positive = (lik_positive_given_strep * prior_strep) + (lik_positive_given_no_strep * prior_no_strep)

post_step_given_positive = (lik_positive_given_strep * prior_strep)/ total_positive

print(f"probability of having strep given a positive test:{post_step_given_positive*100:.4F}%")