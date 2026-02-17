repo = InMemoryTaskRepo()
svc = TaskService(repo)

svc.create("a")
svc.create("b")
svc.mark_done(2)

print(repo.list_all())
print(svc.summary())
