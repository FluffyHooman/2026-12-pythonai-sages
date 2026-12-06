---
url: https://python3.info/network/web/async.html
---

# Web Async
* You want your *WSGI* server to respond to incoming requests as quickly as possible.
* Each request ties up a worker process until the response is finished.
* Moving work off those workers by spinning up asynchronous jobs as tasks in a queue is a straightforward way to improve *WSGI* server response times.

```pycon



```

## ASGI
* https://asgi.readthedocs.io/en/latest/

```pycon



```

## ``Celery``

```pycon



```

## Celery daemon
* `celeryd`
* Executes tasks
* Workers that handle whatever tasks you put
* Each worker will perform a task
* When the task is completed will pick up the next one
* The cycle will repeat continuously
* Waiting idly when there are no more tasks

```pycon



```

## Celerybeat
* scheduler
* cron like
* example execution:

```pycon



```

## Install

```pycon



```

## Basic usage

```pycon



```

## More info
* http://docs.celeryproject.org/en/latest/getting-started/first-steps-with-celery.html
* https://www.youtube.com/watch?v=68QWZU_gCDA
* https://www.youtube.com/watch?v=-ISgjBQDnhw

```pycon



```

## ``RabbitMQ``
* *RabbitMQ* is the most widely deployed open source message broker
* Implementation of the *Advanced Message Queuing Protocol* (*AQMP*)
* *AQMP* is an open standard

```pycon



```

## Config

```pycon



```

## Management Console
* Manage users and their permissions and roles
* Create new queues
* Manage queues, monitor their consumption rate etc.
* Purge data which is currently on queues
* Send and receive messages
* Memory usage against each queue and by the overall process

```pycon



```

## Manage RabbitMQ

```pycon



```

