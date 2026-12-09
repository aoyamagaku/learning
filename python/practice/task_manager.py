class Task:
    def __init__(self, id, title, priority):
        self.id = id
        self.title = title
        self.priority = priority
        self.is_done = False


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, new_task):
        task = self.find_task(new_task.id)
        if task is None:
            self.tasks.append(new_task)
            return True
        return False

    def find_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id):
        task = self.find_task(task_id)
        if task is not None:
            if not task.is_done:
                task.is_done = True
                return True
        return False

    def delete_task(self, task_id):
        task = self.find_task(task_id)
        if task is not None:
            self.tasks.remove(task)
            return True
        return False

    def get_active_tasks(self):
        active_tasks = []

        for task in self.tasks:
            if task.is_done == False:
                active_tasks.append(task)

        sorted_tasks = sorted(active_tasks, key=lambda task: task.priority, reverse=True)
        return sorted_tasks