import os
import re
import xml.etree.ElementTree as ET


def minify_xml(xml_string):
    # Remove newlines and extra whitespace between tags
    return re.sub(r'>\s+<', '><', xml_string.replace('\n', '').strip())

def clean_xmi_attributes(xmi_string, attributes_to_remove):
    # Register the namespace (change 'xmi' and 'http://www.omg.org/XMI' if needed)
    if 'xmlns:xmi' not in xmi_string:
        xmi_string = xmi_string.replace(
            '<packagedElement', 
            '<packagedElement xmlns:xmi="http://www.omg.org/XMI" xmlns:uml="http://www.omg.org/spec/UML"'
        )
        
    namespaces = {
        'xmi': 'http://www.omg.org/spec/XMI',
        'uml': 'http://www.omg.org/spec/UML',
        'SysML': 'http://www.omg.org/spec/SysML/20161101/SysML',
        'EAUML': 'http://www.sparxsystems.com/profiles/EAUML/1.0'
        }
    
    for prefix, uri in namespaces.items():
        ET.register_namespace(prefix, uri)

    # Parse the XMI string
    root = ET.fromstring(xmi_string)
    
    # Define function to strip attributes with namespaces
    def clean_attributes(element):
        for attr in attributes_to_remove:
            # Check for namespace in the attribute
            if ':' in attr:
                prefix, local_attr = attr.split(':', 1)
                # Get the full namespace URL for the prefix
                ns_attr = f"{{{namespaces[prefix]}}}{local_attr}"
            else:
                ns_attr = attr  # No namespace, regular attribute
            
            # Remove the attribute if it exists in the element
            if ns_attr in element.attrib:
                del element.attrib[ns_attr]

        new_attrib = {}
        for k, v in element.attrib.items():
            if k.startswith("xmi:"):
                new_key = k.split(":", 1)[1]
            else:
                new_key = k
            new_attrib[new_key] = v
        element.attrib = new_attrib
    
        # Recur for all child elements
        for child in element:
            clean_attributes(child)
    
    # Start the attribute removal process
    clean_attributes(root)
    
    # Convert the cleaned XML back to a string
    cleaned_xmi_string = ET.tostring(root, encoding='unicode')
    cleaned_xmi_string = remove_namespace_declarations(cleaned_xmi_string).replace(">\s+<","><")
    cleaned_xmi_string = minify_xml(cleaned_xmi_string)
   # cleaned_xmi_string = cleaned_xmi_string.replace('"', '\\"')
    return cleaned_xmi_string

def remove_namespace_declarations(xml_string):
    # Remove namespace declarations like xmlns:xmi="http://www.omg.org/XMI"
    return re.sub(r'\sxmlns:[a-zA-Z0-9]+="[^"]+"', '', xml_string)

def extract_model_definition_from_xml(file_path, attributes_to_remove):
    with open(file_path, 'r', encoding='unicode_escape') as file:
                content = file.read()
            
    model_match = re.search(r'<uml:Model.*?>(.*?)</uml:Model>', content, re.DOTALL)
    if model_match:
        model_content = f"<umlModel>{model_match.group(1).strip()}</umlModel>"
        cleaned = clean_xmi_attributes(model_content, attributes_to_remove)
    else:
        raise Exception("No <uml:Model> element found!")

    return cleaned