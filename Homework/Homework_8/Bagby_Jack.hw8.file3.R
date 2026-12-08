#Author Jack Bagby
# Date: 2025-10-27

y <- c(112, 152, 212, 258, 306, 309, 315, 310,
      298, 290, 303, 295, 311, 308, 299, 309)
 
# Time in days
t <- seq(0, length(y)-1)
 
plot(t, y, main = "Daily beetle counts", type = "o", xlab = "days", ylab = "beetles")
 
 
# Remove the last data point (why?)
y_1 = y[-length(y)]                          
 
# To pause between plots
par(ask=TRUE)                                
 
# Create a rate vector and load it with computed rates
scaled_rate = 0
 
for(i in 1:(length(y)-1)) {
    scaled_rate[i] = (y[i+1] - y[i])  / y[i]
}
 
#print(rate)
 
# Plot 15 points and compute best line for them
#plot(y_1, scaled_rate, col = "red", main = "Least square fit to scaled rates")
 
#best_fit_line = lm(scaled_rate~y_1)       #compute line using lm() and save
#abline(best_fit_line)                     #add the graph of the line 
#print(best_fit_line)                      #print intercept and slope of line

phaser_val = c(1.1200000000E+002, 1.6240141270E+002, 2.1102109521E+002, 2.4922164705E+002, 2.7468013300E+002, 2.8983894289E+002, 2.9826654374E+002, 3.0277395615E+002, 3.0513484816E+002, 3.0635790957E+002, 3.0698790773E+002, 3.0731146451E+002, 3.0747738651E+002, 3.0756240630E+002, 3.0760595379E+002)

phaser_avg = mean(phaser_val)
beetle_avg = mean(y)
print(phaser_avg)
print(beetle_avg)
print(phaser_avg - beetle_avg)
