# Towards LLM-enhanced Conflict Detection and Resolution in Model Versioning

## About

This project contains the sources for testing conflict detection and resolution using LLM assistants. The implementation leverages GPT-4o and a series of example cases pertaining to certain conflict types. Each example case consists of the model definition and two change descriptions ("diffs") generated through a 2-way comparison using [LemonTree.Automation](https://www.lieberlieber.com/lemontree/en/automation-2/).

## Requirements

- Python: The implementation was tested using Python 3.9.2, dependencies are provided for setting up a conda or virtual (venv) environment.
- OpenAI API Key: Using the GPT-4o model requires access to the OpenAI API (https://platform.openai.com/) with the key to be provided in the _.env_ file in the root directory.

 
## Installation setup

The prompt generation and invoking GPT-4o is done in a Jupyter Notebook. The notebook can be fired up from a setup conda environment (initialized from **environment.yml**) or venv (initialized from **requirements.txt**). In case of using venv, the environment is to be created with a compatible Python version (e.g., 3.9.2).

- To setup a virtual environment (venv):
  ```bash
  python -m venv .venv
  source .venv/bin/activate # On Windows: .venv\Scripts\activate
  pip install -r requirements.txt
  ```

- Then, fire up jupyter notebook (in the root directory):
  ```bash
  jupyter notebook .
  ```

- A valid API key is required in the _.env_ file in the root directory to access the OpenAI API.  
  Create a new file named _`.env`_ in the root directory and insert the following:

  ```env
  API_KEY=<YOUR_API_KEY>
  ```

## Run test cases

- The notebook has code to set up the LLM assistants and run either a single case (<i># Run single case</i>) or a series of cases (<i># Run case series</i>).
- LLM responses are saved in the model’s folder, inside the <i>evaluation_examples</i> subfolder with descriptions of the model and changes.
