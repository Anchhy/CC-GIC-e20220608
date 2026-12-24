# Cloud Lab 8 Submission — Cost Estimation

Copy this template to `cc-lab-YOUR_ID/lab8/README.md` in your own repository. Follow [the instructions](lab8-instruction.md). Put your screenshots in `lab8/images/` and your CSV export in `lab8/estimate.csv`.

- **Student name:** ET Anchhy
- **Student ID:** e20220608
- **Date completed:** 16/12/2026
- **Public estimate link:** https://calculator.aws/#/estimate?id=e7a25958a4359bf3132fe5d8e1e7d3fbbf42e6c4
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.28 |
| Amazon RDS for MySQL | 244.92 | 2,939.04 |
| **Total** | **328.58** | **3,942.96** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. Which service costs the most in your estimate? Give one reason from its configuration.

   **Amazon RDS for MySQL** costs the most at **244.92 USD/month** (**2,939.04 USD/year**), making up about 74.5% of the total estimate. A key reason from its configuration is the **Multi-AZ** deployment with a `db.m6g.large` instance and 100 GB of `gp2` storage: Multi-AZ provisions a synchronously replicated standby instance and duplicate storage in a second Availability Zone, doubling both compute and storage costs compared to a Single-AZ setup.

2. Change the RDS deployment from **Multi-AZ** to **Single-AZ** (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?

   Switching from **Multi-AZ** to **Single-AZ** cuts the RDS cost exactly in half—from **244.92 USD/month** (2,939.04 USD/year) down to **122.46 USD/month** (1,469.52 USD/year), because both the `db.m6g.large` instance cost and the 100 GB `gp2` storage cost are reduced by 50%. By choosing Single-AZ, you lose **high availability and automatic failover**: there is no standby replica in another Availability Zone, so an AZ outage, instance failure, or routine maintenance/patching causes database downtime rather than failing over automatically.

3. The EC2 workload uses **Daily spike traffic** (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?

   On-Demand EC2 instances are billed only for the time they run, so scaling down to 1 baseline instance outside peak hours avoids paying for idle capacity. With **Daily spike traffic** (Monday–Friday, 1 baseline instance scaling to 2 instances only during the 8-hour 30-minute daily peak), the EC2 compute cost is **11.86 USD/month**, whereas running 2 `t4g.small` instances 24/7 at 0.0168 USD/hour (730 hours/month each) would cost **24.53 USD/month** for compute alone—more than twice as much.

4. Why is it useful to estimate the cost of an architecture **before** deploying it?

   Estimating costs before deployment helps you plan budgets accurately, identify the largest cost drivers early (such as Multi-AZ RDS here), compare alternative architectures and pricing options (for example, Multi-AZ vs. Single-AZ or On-Demand vs. Savings Plans) at zero cost, and prevent unexpected or high monthly AWS bills once resources go live.

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.
