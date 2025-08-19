import json

def process_file(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as infile, open(output_path, 'w', encoding='utf-8') as outfile:
        for line in infile:
            try:
                data = json.loads(line.strip())
                if 'input' in data:
                    del data['input']
                # Ensure 'instruction' and 'output' are present
                if 'instruction' in data and 'output' in data:
                    # Use ensure_ascii=False to keep Chinese characters as they are
                    outfile.write(json.dumps(data, ensure_ascii=False) + '\n')
            except json.JSONDecodeError:
                # Handle cases where a line is not a valid JSON
                print(f"Skipping invalid JSON line: {line.strip()}")

if __name__ == "__main__":
    input_file = 'datasets/generated_solutions.jsonl'
    output_file = 'datasets/generated_solutions_processed.jsonl'
    process_file(input_file, output_file)
    print(f"Processed file saved to {output_file}")
