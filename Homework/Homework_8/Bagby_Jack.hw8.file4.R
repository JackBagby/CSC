# Compute least-square line fit for 3 data points
x3 = c(-1, 0, 1.8)
y3 = c(1.1, 2.05, -0.5)
 
plot(x3, y3, main="Best-fit line through 3 points", xlim=c(0, 4), ylim = c(0, 4)) 
fit3 = lm(y3 ~ x3)
abline(fit3, col = "red")
print(fit3)
 
# Lots more info about the fitness
print(summary(fit3)) 

 
plot(x3, y3, main="Unique parabola through 3 points", xlim=c(-4, 3), ylim = c(-4, 2)) 
fit_parabola3 = lm(y3 ~ x3 + I(x3^2))
print(fit_parabola3 )
curve(coef(fit_parabola3)[1] + coef(fit_parabola3)[2]* x + coef(fit_parabola3)[3]*x^2, 
      -4, 3, col = "red", add=TRUE)
 
