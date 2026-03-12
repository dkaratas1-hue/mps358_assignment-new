# Clear the memory
rm(list=ls());gc()

# This is required for the clogit command
library(survival)

# Q1: commands from the lecture notes: RSA examples
pathex = read.csv('mps358_path_rsa_beta1.0_kappa0.01.csv',sep=',',header=TRUE)
rsa1 = glm(Observed~resource,family=binomial(link=logit),data=pathex)
summary(rsa1)
pathex = read.csv('mps358_path_rsa_beta1.0_kappa0.50.csv',sep=',',header=TRUE)
rsa2 = glm(Observed~resource,family=binomial(link=logit),data=pathex)
summary(rsa2)

# Q1: commands from the lecture notes: iSSA examples
pathex = read.csv('mps358_path_issa_beta1.0_kappa0.01.csv',sep=',',header=TRUE)
issa1 = clogit(Observed ~ resource + StepLength + strata(strata), data = pathex)
issa1
pathex = read.csv('mps358_path_issa_beta1.0_kappa0.50.csv',sep=',',header=TRUE)
issa2 = clogit(Observed ~ resource + StepLength + strata(strata), data = pathex)
issa2