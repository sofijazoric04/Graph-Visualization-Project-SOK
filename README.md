# Graph-Visualization-Project-SOK

Team number 6 consists of four members:
Kristina Pavličević, Neda Simonić, Milica Ćorilić and Sofija Zorić

## Workspace storage

The Django application can create one `WorkspaceManager` in its
`AppConfig.ready()` with an `InMemoryGraphRepository` and share it with the
platform service. The manager is process-local, so workspaces are lost when
the process restarts. If the web app serves multiple independent users, keep
a separate manager for each user session.

## Starting the app  

To start the app, we first have to activate our own virtual envionment.  \
Run this command in terminal opened in folder where main.py is: 
  >_.\.venv\Scripts\Activate.ps1_ in Powershell  \
  >_.venv\Scripts\activate.bat_ in CMD  \
  >_source .venv/bin/activate_ in Linux Terminal/MacOS


  \
Next, we want to install all required packages, specified in requirements.txt:
  >_python -m pip install -r requirements.txt_

  \
We will now run written tests to assure every component is working as intended.  \
We can do that by running all tests at once:
  >_python -m unittest discover -s core/core/tests -v_  \
  >_pytest api/api/tests/ -v_

Or by running them separately:
  >_python -m unittest core.core.tests.TestFilterQuery -v_  \
  >_python -m unittest core.core.tests.TestGraphStorage -v_  \
  >_python -m unittest core.core.tests.TestOperators -v_  \
  >_python -m unittest core.core.tests.TestPluginCommunications -v_  \
  >_python -m unittest core.core.tests.TestQueryHistory -v_  \
  >_python -m unittest core.core.tests.TestSearchQuery -v_  \
  >_pytest -v api/api/tests/test_edge.py_  \
  >_pytest -v api/api/tests/test_node.py_  \
  >_pytest -v api/api/tests/test_graph.py_  

  \
After that, we will install packages in editable mode so that we can import it from active .venv  \
We **don't** have to reinstall the packages after every update.  \
Run next commands in Powershell:
  >_python -m pip install -e ./core_  \
  >_python -m pip install -e ./api_  \
  >_python -m pip install -e ./simple_visualizer_  \
  >_python -m pip install -e ./block_visualizer_  \
  >_python -m pip install -e ./data_source_plugin_1_  \
  >_python -m pip install -e ./data_source_plugin_2_

  \
All that is left is to run main.py and ensure all our plugins are loaded and recognized properly:
  >_python main.py_
