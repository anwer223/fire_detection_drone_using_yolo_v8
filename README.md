# Fire detection drone — YOLOv8 experiments

Software experiments for a drone-based fire monitoring project. The repository includes YOLOv8 training and inference, exploratory sensor fusion and a simple grid-based fire spread visualization.

[Technical report](quad_book.pdf)

## Files

- `train_fire_yolo.py` — YOLOv8n training.
- `inference.py` — detection using trained weights.
- `rule_based_model.py` and `spread_visualizer.py` — experimental grid model and visualization.
- `weather_fetcher.py` — simulated weather inputs.
- `fire_fusion.py` and `false_alarm_filter.py` — early sensor-fusion experiments, not integrated hardware drivers.

The training dataset, trained fire-specific weights and physical sensor drivers are not included. The grid model is illustrative, not a validated wildfire forecast. This is a research prototype, not an operational fire safety system.
