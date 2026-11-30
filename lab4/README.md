# Cloud Lab 4 Submission — Amazon VPC

Answers and screenshot checklist for the Amazon VPC lab. The screenshots referenced
below have not yet been added to this repository.

- **Student name:** ET Anchhy
- **Student ID:** e20220608
- **Learner Lab user name:** ET_ANCHHY
- **Date completed:** Not recorded.

---

## VPC and internet gateway

![lab4-vpc](images/01-vpc.png)

![Internet gateway attached](images/02-internet-gateway.png)

## Public subnet

![Public subnet](images/03-public-subnet.png)

![Public route table](images/04-public-route-table.png)

![EC2 instance in the public subnet](images/05-ec2-public.png)

![Internet test from the public subnet](images/06-test-public.png)

## Private subnet

![Private subnet](images/07-private-subnet.png)

![NAT gateway](images/08-nat-gateway.png)

![Private route table](images/09-private-route-table.png)

![EC2 instance in the private subnet](images/10-ec2-private.png)

![Internet test from the private subnet](images/11-test-private.png)

---

## Questions

### 1. The VPC is `10.0.0.0/24` and the subnets are `10.0.0.0/25` and `10.0.0.128/25`. How many IP addresses does each block contain, and why do the two subnets not overlap?

An IPv4 block contains `2^(32 - prefix length)` addresses.

| Block | Address range | Total addresses |
| --- | --- | --- |
| VPC: `10.0.0.0/24` | `10.0.0.0` to `10.0.0.255` | 256 |
| Public subnet: `10.0.0.0/25` | `10.0.0.0` to `10.0.0.127` | 128 |
| Private subnet: `10.0.0.128/25` | `10.0.0.128` to `10.0.0.255` | 128 |

The first subnet ends at `.127` and the second starts at `.128`, so no address
belongs to both. Together they cover the VPC's entire `/24` range. AWS reserves
the first four and last address of each subnet, leaving **123 assignable addresses
per subnet** in this lab.
[AWS: subnet CIDR blocks](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html).

### 2. Both subnets are in the same VPC. What exactly makes `lab4-public-subnet` public and `lab4-private-subnet` private?

The distinction comes from the subnet's associated **route table**. The required
routes for this lab are:

| Subnet | VPC route | Default IPv4 route |
| --- | --- | --- |
| `lab4-public-subnet` | `10.0.0.0/24` to `local` | `0.0.0.0/0` to the internet gateway |
| `lab4-private-subnet` | `10.0.0.0/24` to `local` | `0.0.0.0/0` to the public NAT gateway |

The public subnet has a direct route to the internet gateway; the private subnet
does not. A subnet's name alone does not change its connectivity. For direct IPv4
internet access, an EC2 instance in the public subnet also needs a public IPv4
address or Elastic IP, plus security group and network ACL rules allowing the traffic.
[AWS: subnet types](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html),
[AWS: internet gateway connectivity](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html).

### 3. Why is the NAT gateway placed in the **public** subnet and not in the private one?

The lab's public NAT gateway needs an **Elastic IP** and a route through the
internet gateway to reach the internet. The public subnet supplies that route.
The private subnet sends its internet-bound traffic to the NAT gateway, which
translates the source address and forwards the traffic through the internet gateway.
Return traffic is translated back to the private instance. Placing this gateway
in a subnet without an internet gateway route would leave it without the required
internet path.
[AWS: NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html).

### 4. `lab4-ec2-02` has no public IP address. Can someone on the internet open a connection to it? Can it download updates? Explain both answers.

Someone on the internet cannot open a **direct, unsolicited IPv4 connection** to
this instance in the lab configuration. Its private address is not publicly
routable, and the NAT gateway does not accept new inbound connections on its behalf.

It **can download updates** by initiating an outbound connection through the NAT
gateway and internet gateway. Replies to that connection are sent back to the
instance. This requires the NAT gateway to be available, the routes to be correct,
DNS to work, and security groups and network ACLs to permit the traffic.
[AWS: outbound access through a NAT gateway](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html).

### 5. You tested internet access with Systems Manager instead of SSH. Why did the instances need `LabInstanceProfile` for this?

An instance profile supplies the EC2 instance with an **IAM role and temporary AWS
credentials**. In this lab, `LabInstanceProfile` must give SSM Agent the permissions
to register with Systems Manager and open the control and data channels used by
Session Manager. These are permissions provided by `AmazonSSMManagedInstanceCore`
or an equivalent policy. A network route alone does not grant those permissions.
[AWS: instance permissions for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-instance-permissions.html).

SSM Agent must also be installed and running, and it needs outbound HTTPS access
on **TCP port 443** to the required Systems Manager endpoints. In this lab, the
private instance can reach them through the NAT gateway. Interface VPC endpoints
are another option. Session Manager uses connections initiated by the agent, so
opening inbound SSH port 22 is not required for this test.
[AWS: Systems Manager endpoint connectivity](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-create-vpc.html).

## Problems and how I solved them

No troubleshooting history or error screenshots are recorded in this repository.

## AI note

AI assistance was used to draft these explanations. The distinction between public
and private subnets was checked against the AWS routing documentation linked above.
The actual configuration and test results still need screenshot evidence.

## Clean up

- [ ] Instances terminated.
- [ ] NAT gateway deleted and its Elastic IP released.
- [ ] Internet gateway detached and deleted.
- [ ] `lab4-vpc` deleted.
