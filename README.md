# AI_LLM_Mistral_export_pdf_questions_to_json

This is Python code that reads an exam PDF file, detects all available questions, and extracts them to JSON format using Mistral AI LLM.

Mistral AI LLM is specialized in parsing PDFs and extracting structured data in markdown format. This code works fine with the free Mistral plan.

The project runs inside a Docker image to enable deployment on Docker Swarm or Kubernetes. To test on a local machine, the Docker image starts through Docker Compose.


## How to use
#### Create a Mistral API KEY
- Open your browser and go to https://v2.auth.mistral.ai/login?flow=eb0bd805-061b-4466-be08-123ae17d62b8. 
- Create an account
- create an API Key on https://admin.mistral.ai/organization/api-keys.  
- Copy you your API KEY
#### Run Project
- open project in your IDE (Ex.: VScode)
- open `docker-compose.yml` file
- paste Mistral Api Key in the variable `MISTRAL_API_KEY`
- open your terminal
- go to project folder
- type `docker-compose run --service-ports --rm app`

If everything goes well :D, you should see session `root@cd4af43bbf7b:/workspace#`

Inside the session, type `poetry run python export.py sample.pdf`.  The result should be something like that:
```
```json
{
  "file_name": "sample.pdf",
  "discipline": "Vestibular Medicina - 2º Semestre de 2025",
  "questions": [
    {
      "number": 1,
      "type": "open_response",
      "discipline": "Química",
      "statement": "O vinho do Porto é um dos exemplos mais conhecidos de vinhos fortificados, os quais têm sabor e aroma diferenciados, advindos da presença de diversos compostos orgânicos em sua composição. A molécula de um dos compostos orgânicos que conferem a essas bebidas aroma de flores é representada pela seguinte fórmula estrutural: ![img-3.jpeg]",
      "items": [
        {
          "a": "Identifique a função orgânica a que pertence o grupo funcional oxigenado presente na molécula do composto orgânico cuja fórmula estrutural está representada. Classifique a cadeia carbônica dessa molécula quanto ao seu grau de saturação."
        },
        {
          "b": "Sabendo que o vinho do Porto apresenta, em média, 20% de álcool (etanol) em volume, calcule o volume, em mL, de álcool contido em uma dose de 50 mL desse vinho. Considerando a densidade do etanol d = 0,8 g/mL, calcule a massa, em g, de etanol presente nessa dose."
        }
      ]
    },
    {
      "number": 2,
      "type": "open_response",
      "discipline": "Química",
      "statement": "Uma empresa chinesa divulgou em 2025 a produção de uma bateria que emprega uma tecnologia inovadora, permitindo a construção de dispositivos de pequenas dimensões com vida útil de várias décadas. A configuração dessa bateria compreende três camadas: uma camada fina central contendo o radioisótopo artificial ⁶³Ni circundada por duas camadas de um semicondutor de diamante. ![img-4.jpeg] O radioisótopo ⁶³Ni é emissor de partículas beta (₋₁⁰β) e tem meia-vida (t₁/₂) de 100 anos. A equação a seguir representa, de forma simplificada, o decaimento radioativo do ⁶³Ni. ![img-5.jpeg]",
      "items": [
        {
          "a": "Calcule a quantidade de nêutrons do radioisótopo ⁶³Ni. Qual é o tipo de ligações químicas existentes entre os átomos de carbono que formam a estrutura tridimensional do diamante?"
        },
        {
          "b": "Calcule, em relação ao seu valor inicial, o percentual de atividade radioativa máxima do ⁶³Ni presente na bateria após o período de 200 anos. Usando a notação ₂ᵃX, represente o elemento químico formado no processo de decaimento do radioisótopo ⁶³Ni."
        }
      ]
    },
    {
      "number": 3,
      "type": "open_response",
      "discipline": "Química",
      "statement": "Perovskitas são compostos cristalinos com fórmula unitária genérica ABX₃, sendo A e B dois cátions distintos e X um ânion. Uma perovskita de fórmula CH₃NH₃PbI₃ foi sintetizada a partir da interação do vapor de iodeto de metilamônio (CH₃NH₃I) e o composto sólido PbI₂, conforme representado no esquema a seguir. ![img-7.jpeg]",
      "items": [
        {
          "a": "Com base na Classificação Periódica, identifique o grupo ao qual pertence o ânion da perovskita CH₃NH₃PbI₃. Determine a carga do cátion chumbo no composto PbI₂."
        },
        {
          "b": "Represente a fórmula estrutural do cátion molecular metilamônio, (CH₃NH₃)⁺. Qual a geometria espacial das ligações ao redor do átomo de carbono desse íon molecular?"
        }
      ]
    },
    ...
    ```