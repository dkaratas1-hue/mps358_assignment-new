# Clear the memory
rm(list=ls());gc()

# This is required for the clogit command
library(survival)

# Q1: commands from the lecture notes
ssfex1 = read.csv('mps358_ssf_rf1_beta1_2.csv',sep=',',header=TRUE)
beta1sim = clogit(ssfex1$Observed ~ ssfex1$resource + ssfex1$StepLength + strata(ssfex1$strata), data = ssfex1)
beta1sim

# Q1: beta=3
ssfex3 = read.csv('mps358_ssf_rf1_beta3_2.csv',sep=',',header=TRUE)
beta3sim = clogit(ssfex3$Observed ~ ssfex3$resource + ssfex3$StepLength + strata(ssfex3$strata), data = ssfex3)
beta3sim

# Q1: beta=5
ssfex5 = read.csv('mps358_ssf_rf1_beta5_2.csv',sep=',',header=TRUE)
beta5sim = clogit(ssfex5$Observed ~ ssfex5$resource + ssfex5$StepLength + strata(ssfex5$strata), data = ssfex5)
beta5sim

# Q2: failure to correct for step length
ssfex = ssfex3 # For example, set ssfex to ssfex3, read from mps358_ssf_rf1_beta3_2.csv
sim = clogit(ssfex$Observed ~ ssfex$resource + strata(ssfex$strata), data = ssfex)
sim

# Q5: include bearings
ssfbear<-read.csv('mps358_ssf_rf1_beta1_bearings2.csv',sep=',',header=TRUE)
ssfbear1<-clogit(ssfbear$Observed ~ ssfbear$resource + ssfbear$StepLength + ssfbear$CosTA + strata(ssfbear$strata), data=ssfbear)
ssfbear1