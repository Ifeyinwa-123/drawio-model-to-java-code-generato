import xml.etree.ElementTree as ET
import os
import sys


def parse_model(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()

    classes = {}          # {id: class_name}
    relationships = []    # (source_class, target_class, field_name, cardinality)

    
    # Extract Classes (Rectangles)
   
    for cell in root.iter("mxCell"):
        if cell.get("vertex") == "1" and cell.get("parent") == "1":
            value = cell.get("value")
            if value:
                classes[cell.get("id")] = value.strip()

    
    #  Extract Relationships (Edges)
   
    for cell in root.iter("mxCell"):
        if cell.get("edge") == "1":

            source_id = cell.get("source")
            target_id = cell.get("target")
            cardinality = cell.get("value")  # this is 0..*, 1, etc
            edge_id = cell.get("id")

            # Find the label attached to this edge
            field_name = None
            for child in root.iter("mxCell"):
                if child.get("parent") == edge_id and child.get("vertex") == "1":
                    field_name = child.get("value")
                    break

            if source_id in classes and target_id in classes and field_name:
                source_class = classes[source_id]
                target_class = classes[target_id]

                relationships.append(
    (source_class, target_class, field_name + "_" + target_class.lower(), cardinality)
)


    return classes.values(), relationships


def generate_java_class(class_name, relationships, output_dir):
    lines = []
    lines.append("import java.util.List;")
    lines.append("")
    lines.append(f"public class {class_name} " + "{")
    lines.append("")

    for (src, tgt, field, card) in relationships:
        if src == class_name:

            if card in ["0..*", "*"]:
                lines.append(f"    private List<{tgt}> {field};")
            else:
                lines.append(f"    private {tgt} {field};")

    lines.append("")
    lines.append("}")

    file_path = os.path.join(output_dir, f"{class_name}.java")

    with open(file_path, "w") as f:
        f.write("\n".join(lines))


def generate_code(xml_path, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    classes, relationships = parse_model(xml_path)

    for class_name in classes:
        generate_java_class(class_name, relationships, output_dir)


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python generator.py <model.xml> <output_dir>")
        sys.exit(1)

    xml_file = sys.argv[1]
    output_directory = sys.argv[2]

    generate_code(xml_file, output_directory)
    print("Code generation completed successfully.")
