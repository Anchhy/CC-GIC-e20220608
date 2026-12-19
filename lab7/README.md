# Cloud Lab 7 Submission — API Gateway and DynamoDB

Copy this template to `cc-lab-YOUR_ID/lab7/README.md` in your own repository. Follow [the instructions](lab7-instruction.md). Put your screenshots in `lab7/images/` and your three scripts in `lab7/`.

- **Student name:** ET Anchhy
- **Student ID:** e20220608
- **Learner Lab user name:** ET_ANCHHY
- **Date completed:** 17/12/2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

   The `Fruits` table uses a **composite primary key** consisting of a partition key (`Name`) and a sort key (`Color`). DynamoDB requires the *combination* of partition key and sort key to be unique, not the partition key alone. Because `("Apple", "Red")` and `("Apple", "Green")` have different sort keys, DynamoDB stores them as two separate items under the same `Apple` partition.

2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

   The REST API exposes `GET /fruit/{name}?color=...` to follow REST conventions for retrieving a resource. However, Amazon DynamoDB's HTTP API is RPC-style: every operation—including read actions like `GetItem`—is sent as an HTTP `POST` request with a JSON body specifying the `TableName` and `Key`. API Gateway's AWS service integration translates the incoming `GET` request into the `POST` request that DynamoDB requires.

3. What does a mapping template do? Use your GET template as the example: where does each value come from?

   A mapping template (written in Velocity Template Language, VTL) transforms the client's incoming request into the exact JSON payload expected by the backend AWS service. In my GET mapping template for `GetItem`:
   - `"TableName": "Fruits"` is hardcoded directly in the template.
   - `"Name": {"S": "$util.escapeJavaScript($input.params('name'))"}` gets the fruit name from the URL **path parameter** (`{name}` in `/fruit/{name}`, such as `Apple`), escapes it for JSON, and wraps it in DynamoDB's string type format (`"S"`).
   - `"Color": {"S": "$util.escapeJavaScript($input.params('color'))"}` gets the color from the URL **query string parameter** (`?color=...`, such as `Red`), escapes it, and wraps it in DynamoDB's string type format (`"S"`).

4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

   The request failed with an HTTP **400 Bad Request** error (missing required request parameter). Because `color` is marked as a **Required** URL query string parameter on the GET method request and the `ValidateFruit` request validator is attached, API Gateway rejects requests missing `color` before invoking DynamoDB. Even without a request validator, DynamoDB's `GetItem` requires the full composite primary key (`Name` and `Color`), so omitting `color` cannot identify an item and produces an error or empty result.

5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

   - **Advantage:** Lower latency, lower cost, and less operational overhead—there is no server to manage and no Lambda function to invoke, avoiding Lambda cold starts and extra invocation billing.
   - **Limit:** Limited business logic and transformation capability—you are restricted to VTL mapping templates, so complex validation, multi-step workflows, calling multiple services, or custom processing cannot be implemented easily without adding Lambda or a backend service, and DynamoDB returns raw typed JSON (`{"S": "..."}`) unless you also configure response mapping templates.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [ ] `FruitsAPI` deleted.
- [ ] `Fruits` table deleted.
