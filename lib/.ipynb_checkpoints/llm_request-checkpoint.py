import json
import ast
import os

def llm_request(client, usr_prompt, assistant, out_path): 
    thread = client.beta.threads.create(
            messages=[{"role": "user", "content": usr_prompt}]
    )
    run = client.beta.threads.runs.create_and_poll(
          thread_id=thread.id,
          assistant_id=assistant.id
        )
    if run.status == 'completed': 
        messages = client.beta.threads.messages.list(
            thread_id=thread.id
        )
        ms = client.beta.threads.messages.list(thread.id)
        j = ast.literal_eval(ms.data[0].content[0].text.value)
    
        json_object = json.dumps(j, indent=4)
         
        with open(out_path, "w") as outfile:
            outfile.write(json_object)
            print("Response saved @ ", out_path)
        return j
    else:
        print(run.status)
