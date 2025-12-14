import os
import datetime
from collections import deque
from service.pattern.borg_singleton import Borg


class HitsDBHandler(Borg):
    def __init__(self):
        Borg.__init__(self)
        # self.hits_db = self._hits_db # <- This member is provided via inheritance from Borg
        self.interval = int(os.environ.get('interval', 0))
        self.max_rate = int(os.environ.get('requestRate', 0))

    def is_url_visited(self, url : str):
        return bool(self.hits_db) and (url in self.hits_db)

    def add_new_url(self, url : str):
        if url not in self.hits_db:
            # self.hits_db[url] = {"recent_interval_reqs_queue": deque(maxlen=self.max_rate)}
            self.hits_db[url] = deque(maxlen=self.max_rate)

    def add_new_url_hit(self, url : str, hit_time : datetime):
        if self.hits_db and url in self.hits_db:
            # requests_queue = self.hits_db.get(url).recent_interval_reqs_queue
            requests_queue = self.hits_db.get(url)
            requests_queue.append(hit_time)

    def is_within_rate(self, url : str, hit_time : datetime):
        result = True
        if url in self.hits_db:
            # requests_queue = self.hits_db.get(url).recent_interval_reqs_queue
            requests_queue = self.hits_db.get(url)
            if requests_queue:
                least_recent = requests_queue.popleft()
                if self.is_diff_within_interval(least_recent, hit_time):
                    if len(requests_queue) + 1 < self.max_rate:
                        requests_queue.appendleft(least_recent)     # return least-recent within interval to head of queue
                        requests_queue.append(hit_time)             # add most-recent (within interval) to end of queue
                    else:
                        requests_queue.appendleft(least_recent)
                        result = False
                else:
                    self.clear_old_requests_from_url_queue(url, hit_time)
            else: # if queue is empty
                requests_queue.append(hit_time)  # add most-recent (within interval) to end of queue
        return result

    def is_diff_within_interval(self, time_prev: datetime, time_new: datetime):
        time_diff = time_new - time_prev
        return time_diff.total_seconds() * 1000 <= self.interval

    def clear_old_requests_from_url_queue(self, url : str, time_new : datetime):
        if url in self.hits_db:
            # requests_queue = self.hits_db.get(url).recent_interval_reqs_queue
            requests_queue = self.hits_db.get(url)
            while True:
                if requests_queue:
                    time_prev = requests_queue.popleft()
                    if self.is_diff_within_interval(time_prev, time_new):
                        requests_queue.appendleft(time_prev)    # return least-recent within interval to head of queue
                        break
                else:
                    break
