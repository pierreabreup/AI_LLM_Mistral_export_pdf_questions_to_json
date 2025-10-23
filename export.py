import os
import json
import pickle
import sys
from mistralai import Mistral

class Assistant:
  instance = None
  def __new__(cls):
    if cls.instance is None:
      api_key = os.getenv('MISTRAL_API_KEY')
      cls.instance = Mistral(api_key=api_key)
    return cls.instance


class PDFQuestionsParser:
  def __init__(self, file_name):
    self.file_name = file_name
    self.questions_images = {}
    self.cache_file_name = f"{self.file_name}.pkl"

  def cache_ocr_response(self,ocr_response):
    with open(self.cache_file_name, 'wb') as f:
      pickle.dump(ocr_response, f)

  def read_orc_response_cache(self):
    if os.path.exists(self.cache_file_name):
      with open(self.cache_file_name, 'rb') as f:
        return pickle.load(f)
    return None
  
  def perform_ocr(self):
    cache = self.read_orc_response_cache()
    if (cache):
      return cache
    
    assistant_client = Assistant()
    uploaded_file = assistant_client.files.upload(
      file={
        "file_name": self.file_name,
        "content": open(self.file_name, "rb")
      },
      purpose="ocr"
    )
    
    signed_url = client.files.get_signed_url(file_id=uploaded_file.id).url

    response = client.ocr.process(
      model="mistral-ocr-latest",
      document={
        "type": "document_url",
        "document_url": signed_url
      },
      include_image_base64=True
    )

    self.cache_ocr_response(response)

    return response
  
  def as_markdown(self):
    pages = self.perform_ocr().pages
    pages_markdown = []

    for i in range(len(pages)):
      page = pages[i]
      text = page.markdown
      images = page.images
      if len(images) > 0:
        self.questions_images[i] = {"images":{}}
        for image in images:
          self.questions_images[i]["images"] = {"id": image.id, "base_64": image.image_base64}
      pages_markdown.append(text)
      
    return "\n\n".join(pages_markdown)


def pdf_questions_as_markdown(file_name):
  return PDFQuestionsParser(file_name).as_markdown()

text_model = 'mistral-medium-latest'
assistant_definition = """you are an AI Assistant with document understanding. You will be provided with file name and extract all questions in JSON format keeping the original idiom .

# INSTRUCTIONS
You can read PDF file using `cache_or_parser` tool. It will read a file content and apply OCR to them, retrieving the content. Use that content to extract questions in JSON format. JSON data must contain: discipline name, statement, itens, number, if 
is a multiple choice or open response. In the statement, preserve image's references. Provide file name information is required"""

tools = [
    {
        "type": "function",
        "function": {
            "name": "pdf_questions_as_markdown",
            "description": "read pdf file and perform OCR on them.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_name": {
                        "type": "string",
                        "description": "the name of file",
                    }
                },
                "required": ["file_name"],
            },
        },
    },
]

if len(sys.argv) == 1:
  print("------------------------------------")
  print("-------> PDF FILE NAME IS REQUIRED!!")
  print("------------------------------------")
  sys.exit(0)

pdf_file_name = sys.argv[1]
client = Assistant()
messages = [{"role": "system", "content": assistant_definition}]
names_to_functions = {
    'pdf_questions_as_markdown': pdf_questions_as_markdown
}
messages.append({"role": "user", "content": pdf_file_name})

while True:
  response = client.chat.complete(
      model = text_model,
      messages = messages,
      temperature = 0,
      tools = tools
  )
  messages.append({"role":"assistant", "content": response.choices[0].message.content, "tool_calls": response.choices[0].message.tool_calls})


  if response.choices[0].message.tool_calls:
      tool_call = response.choices[0].message.tool_calls[0]
      function_name = tool_call.function.name
      function_params = json.loads(tool_call.function.arguments)
      function_result = names_to_functions[function_name](**function_params)
      messages.append({"role":"tool", "name":function_name, "content":function_result, "tool_call_id":tool_call.id})
  else:
      break

json_data = response.choices[0].message.content
print(json_data)