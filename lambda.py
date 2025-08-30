import json, datetime
import boto3
import botocore.config

def generate_blog(topic: str) -> str:
    prompt = f"""
    <s>[INST]Human: Write a 200 words blog on the topic {topic}
    Assistant:[/INST]
    """

    body = {
        "prompt": prompt,
        "max_gen_len": 512,
        "temperature": 0.5,
        "top_p": 0.9
    }

    try:
        bedrock = boto3.client("bedrock-runtime", region_name = "us-east-1",
                               config=botocore.config.Config(read_timeout=300, retries={'max_attempt': 3}))
        response = bedrock.invoke_model(body=json.dumps(body), modelId="meta.llama3-70b-instruct-v1:0")

        response_content = response.get('body').read()
        response_data = json.loads(response_content)
        blog_details = response_data['generation']
        return blog_details
    
    except Exception as e:
        print(f"Error generating the blog {e}")
        return ""
    
def save_blog_to_s3(s3_key, s3_bucket, generated_blog):
    s3 = boto3.client('s3')
    try:
        s3.put_object(Bucket = s3_bucket, Key = s3_key, Body = generated_blog)
    except Exception as e:
        print("Error when saving the blog to s3")

    
def lambda_handler(event, context):
    event = json.loads(event['body'])
    blogtopic = event['topic']

    generated_blog = generate_blog(topic=blogtopic)

    if generated_blog:
        current_time = datetime.now().strftime('%HM%S')
        s3_key = f"blog-output/{current_time}.txt"
        s3_bucket = 'blog_gen_bedrock'
    else:
        print('No blog was generated!')

    return {
        'statusCode': 200,
        'body': json.dumps('Blog Generation is Completed!')
    }