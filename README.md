# orders-service

A small Python order-processing service. An `Order` model, a `createOrder(order)`
method, a `cancelOrder(order)` method, and sample data that runs locally.

This is an ordinary application — the kind Whirlwinde connects to. Nothing in it
knows about Whirlwinde yet.

Standard library only. Python 3.8+. No virtualenv, no `pip install`.

## Run it

```bash
python3 -m app.main
```

```
  createOrder(1001) — Omar Farooq, amount 1500
  created order 1001

  createOrder(1002) — Jane Smith, amount 250
  created order 1002

  cancelOrder(1002) — Jane Smith
  cancelled order 1002
```

Two orders are created, one is then cancelled — so there are two distinct
business events to attach behaviour to.

## Layout

```
app/
  models/order.py             Order — orderId, customerId, customerName, email, amount
  services/order_service.py   createOrder() and cancelOrder()
  sample_data.py              two sample orders
  db.py                       in-memory stand-in for a datastore
  main.py                     runner
whirlwinde/
  client.py                   emit() — the one call an instrumented app makes
```

## What Whirlwinde does to this repository

Compass reads the code, finds where a described behaviour belongs, and inserts a
single line:

```python
whirlwinde.emit("binding.highValueOrder", order)
```

That is the whole change. The application does not learn what the rule is — the
condition and the transformations live outside this codebase, in a Binding held
by a Conductor. Change the Binding and this application behaves differently
without being edited or redeployed.

In a clean checkout nothing calls `emit()`. Inserting that call is Compass's job.

## About `whirlwinde/client.py`

The only dependency an instrumented application takes on.

`emit()` never raises. If the Conductor is unreachable it prints a warning and
the application carries on — instrumentation must not be able to take down the
thing it is instrumenting.

Point it elsewhere with `CONDUCTOR_URL` (default `http://localhost:4000`).
