# Clear the memory
rm(list=ls());gc()

# Q1: commands from the lecture notes
rsf<-read.csv("mps358_rsf_rf1_beta1_1.csv")
output<-glm(Observed~resource,family=binomial(link=logit),data=rsf)
summary(output)

# Q2: beta=3
rsf<-read.csv("mps358_rsf_rf1_beta3_1.csv")
output<-glm(Observed~resource,family=binomial(link=logit),data=rsf)
summary(output)

# Q2: beta=5
rsf<-read.csv("mps358_rsf_rf1_beta5_1.csv")
output<-glm(Observed~resource,family=binomial(link=logit),data=rsf)
summary(output)

# Q5: resources and central place attraction
rsf<-read.csv("mps358_rsf_rf1_beta1_cp1.csv")
output<-glm(Observed~resource+cp_dist,family=binomial(link=logit),data=rsf)
summary(output)

# Q5: just resources 
rsf<-read.csv("mps358_rsf_rf1_beta1_cp1.csv")
output<-glm(Observed~resource,family=binomial(link=logit),data=rsf)
summary(output)

# Q5: just central place attraction 
rsf<-read.csv("mps358_rsf_rf1_beta1_cp1.csv")
output<-glm(Observed~cp_dist,family=binomial(link=logit),data=rsf)
summary(output)
