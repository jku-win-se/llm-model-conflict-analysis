import subprocess

import xml.etree.ElementTree as ET
from xml.dom import minidom
import re
import os 

def minify_xml(xml_string):
    # Remove newlines and extra whitespace between tags
    return re.sub(r'>\s+<', '><', xml_string.replace('\n', '').strip())

def clean_diff_report(file_path, attr_to_remove):
    input_file = file_path
    tree = ET.parse(input_file)
    root = tree.getroot()

    # Define the namespace if needed
    namespace = '{http://www.lieberlieber.com}'
    changes_element = root.find(f'{namespace}changes')

    # List of attributes to remove
    
     # Remove attributes from all subelements of 'changes'
    if changes_element is not None:
        strip_namespace(changes_element)
        remove_attributes(changes_element, attr_to_remove)


        filter_elements(changes_element)
        #remove_empty_properties(changes_element)
        # Convert to string for pretty-printing
        
        changes_str = ET.tostring(changes_element, encoding='unicode')
        pretty_str = minidom.parseString(changes_str).toprettyxml(indent="  ")
        
        pretty_str = re.sub(r'^\s*<\?xml.*\?>\s*', '', pretty_str)
        # Print the XML subtree
        #pretty_str = pretty_str.replace('"', '\\"')
        return minify_xml(pretty_str)

        
        # Save modified 'changes' subtree to new XML file
        output_tree = ET.ElementTree(changes_element)
        output_tree.write(f'/home/unkwn/Desktop/shared_w10lieberlieber/LemonTree.Automation.Windows_4.1.0/reports/cleaned/{os.path.basename(input_file)}', encoding="utf-8", xml_declaration=True)
    else:
        raise Exception("No <changes> element found in the XML file.")

def strip_namespace(element):
        """Recursively remove namespaces from element tags."""
        for elem in element.iter():
            # Remove namespace using regex to replace {namespace} with an empty string
            elem.tag = re.sub(r'\{.*\}', '', elem.tag)

def remove_attributes(element, attr_list):
        """Recursively remove specified attributes from an element and its subelements."""
        for attr in attr_list:
            if attr in element.attrib and element.tag != "property":
                del element.attrib[attr]
        for child in element:
            remove_attributes(child, attr_list)

def remove_empty_properties(element):
        """Remove <property> elements with both oldValue and newValue as empty strings."""
        for child in list(element):  # Create a list to avoid issues while iterating
            # Check if the element is 'property' and has empty 'oldValue' and 'newValue' attributes
            if child.tag == "property" and child.get("oldValue") == "" and child.get("newValue") == "" and child.get("diffState") != "Unknown":
                element.remove(child)  # Remove <property> element
            else:
                # Recursively apply to child elements
                remove_empty_properties(child)

def filter_elements(element):
        """Filter out elements based on specific criteria:
           1. Retain only <property> elements with name="Name".
           2. Remove <Package> elements with qualifiedName="ReferenceData".
        """
        seen_elements = set()

        for child in list(element):
            # Remove <property> elements that do not have name="Name"

            if (child.tag == "changedProperties" and element.attrib.get("diffState") == "New"):
                element.remove(child)
                continue
            
            if child.tag == "diagram":
                element.remove(child)
                continue

            if child.tag == "property" and child.attrib.get("name") not in ["Name", "Type", "EA Specifics 1.0::TypeString"]:
                element.remove(child)
                continue

            # Remove <Package> elements with qualifiedName="ReferenceData"
            elif child.tag == "package" and child.attrib.get("qualifiedName") == "ReferenceData":
                element.remove(child)
                continue


            tag_attrs_tuple = (child.tag, frozenset(child.attrib.items()))
            if tag_attrs_tuple in seen_elements:
                element.remove(child)
            else:
                seen_elements.add(tag_attrs_tuple)
                # Recursively apply filtering to child elements
                filter_elements(child)