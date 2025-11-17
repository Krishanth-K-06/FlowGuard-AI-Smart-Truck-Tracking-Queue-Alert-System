# tracker.py

from deep_sort_realtime.deepsort_tracker import DeepSort

tracker = DeepSort(
    max_age=50,
    n_init=5,
    max_cosine_distance=0.2,
    nn_budget=100,
)

def track_objects(detections, frame):
    return tracker.update_tracks(detections, frame=frame)
