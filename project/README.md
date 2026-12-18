# Quick Sort Visualizer

## Demo
![Adding Stop](assets/add.webp)
![Stepping](assets/step.webp)

## Problem Breakdown & Computational Thinking

### Queuing New Stop
```mermaid
flowchart TD
    A[/"Adding Stop in Sidebar"/] --> B{Check Value in Textbox}
    B -- no --> A
    B -- yes --> C["Add Stop to Pending Queue"]
    C --> D[/"Update Pending Table"/]
```

### Step trough Sorting
```mermaid
flowchart TD
    A[["Trigger Step"]] --> B{Check State}
    B -- Splitting --> C1["Split 1 Layer Down"] --> C2{Last Layer}
    C2 -- YES --> C3["Merge Next"]
    C2 -- NO --> C4["Split Next"]
    B -- Merging --> D1["Merge 1 Layer Back"] --> D2{Last Layer}
    D2 -- YES --> C4
    D2 -- NO --> C3
    B -- Tree Clean --> E{New Stop in Pending Table}
    E -- YES --> F{Tree Empty}
    F -- YES --> G["Add First Pending Stop"]
    F -- NO --> H["Start Tree with First Pending Stop as Pivot"]
    H --> C2
    Z[/"Render Tree and Update Display"/]
    C3 --> Z
    C4 --> Z
    E -- NO --> Z
    G --> Z
```

## Steps to Run

### Create and activate python venv
```shell
python -m venv venv
./venv/Scripts/activate
```

### Install Requirements
```shell
pip install -r requirements.txt
```

### Run the app
```shell
python app.py
```

## Render Link
[https://queensu-cisc121.onrender.com/](https://queensu-cisc121.onrender.com/)

## Author & AI Acknowledgment

AI was used to help planning, finding libraries and debugging code. No final codes are written by AI. 
