# Kubernetes and Amazon EKS

**ET ANCHHY** · e20220608 · Learner Lab user eee_W_7092838  
AWS activity completed on 1 January 2027 · Room 24 · Player 3 · **7/7 tests passed**

## Part 1 — Kubernetes on my computer

The Docker Desktop exercise is pending. Evidence still needed in `images/` includes 01-local-cluster.png, 02-local-v1.png, 03-self-healing.png and 04-local-v2.png.

## Part 2 — Amazon EKS

| Step | Observed result | Evidence in images/ |
| --- | --- | --- |
| 5. Cluster | tickets-eks became Active in us-east-1 | 05-eks-cluster.png |
| 6. Image | ECR held tickets-web:v2 | 06-ecr-image.png |
| 7. Compute | Two t3.medium workers were Ready | 07-eks-nodes.png |
| 8. Application | Three pods answered through one load balancer | 08-load-balancer.png |
| 9. Availability | All six replicas moved to one node while the site kept answering | 09-node-drain.png |

The Room 24 checker tested `http://a1817c40132b44c138b8824657584f8e-850520767.us-east-1.elb.amazonaws.com:8080`. The address was retired after testing.

The checker observed pod `79dld` replaced by `wpm8j` (name suffixes). Scaling increased the replica count from three to six. A rolling update changed the team code without a missed request. After the drain test, the node was uncordoned.

## Files

[NGINX template](app/default.conf.template) · [Dockerfile](app/Dockerfile) · [Deployment](k8s/deployment.yaml) · [Service](k8s/service.yaml)

The manifests use the local v2 image and three replicas as a starting point. For EKS, set the image to the new ECR URI with tag v2 and set TEAM_CODE to the value issued by the room. The service creates a public load balancer on AWS.

## Questions

1. **Why did the pod return?** The Deployment manages a ReplicaSet. Its controller compares the number of matching active pods with the desired count and creates a replacement when one is missing.
2. **Why can five pods return to three?** Applying a manifest declaring three replicas overrides a manual scale to five. Set replicas to five in the manifest to keep five. Room 24 requested six, so the update used six.
3. **How does readiness help?** The probe checks /whoami. The Service routes traffic to a new pod only once it is ready. The rolling update keeps older pods serving during the transition.
4. **What changes between environments?** Docker Desktop exposes the LoadBalancer Service locally on port 8080. On EKS, AWS provisions a load balancer with a DNS name. Both forward to port 80 in the pods.
5. **How does EKS compare with Fargate?** This lab required selecting and draining EC2 workers. Fargate manages the underlying servers. Kubernetes lets the same application manifests run locally and on EKS.

## Troubleshooting and AI assistance

AI assisted with deployment, verification and this report. The short IAM role name failed. Listing the lab roles revealed the full ARN, and using it allowed the cluster to become Active.

## Cleanup

- [x] Deleted the application and verified the load balancer was gone.
- [x] Confirmed both lab EC2 workers terminated.
- [x] Deleted tickets-nodes, then tickets-eks.
- [x] Confirmed the tickets-web ECR repository was removed.
- [ ] Local Docker Desktop exercise and cleanup pending.
