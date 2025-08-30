# 📝 Blog Generator with AWS Bedrock & Lambda

This project is an AWS Lambda function that generates short blog posts using **Amazon Bedrock** (Meta LLaMA 3 Instruct model) and stores the output in an **S3 bucket**.

---

## 🚀 Features

- Accepts a **topic** from an API Gateway event.
- Calls **AWS Bedrock Runtime** with the `meta.llama3-70b-instruct-v1:0` model.
- Generates a ~200 word blog post.
- Saves the generated blog into an **S3 bucket** under `blog-output/` with a timestamped file name.
- Returns a success response.

---

## 📂 Code Overview

### `generate_blog(topic: str) -> str`

- Creates a prompt with the given topic.
- Calls Bedrock Runtime with model parameters (`max_gen_len`, `temperature`, `top_p`).
- Returns the generated blog text.

### `save_blog_to_s3(s3_key, s3_bucket, generated_blog)`

- Uploads the generated blog text into an S3 bucket.

### `lambda_handler(event, context)`

- Entry point for AWS Lambda.
- Expects an event payload with JSON body:
  ```json
  {
    "topic": "Future of Cloud Computing"
  }
  ```
