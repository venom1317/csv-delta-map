# csv-delta-map

Compare two CSV exports by the first column of the original header. Separate exports with a line containing only ---. Column order may change. Values are compared as strings. Reports changed columns without printing cell contents. Keys remain visible. Reserve the separator line even inside quoted fields.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
id,title,views
a,Hello,10
b,World,11
---
id,views,title
a,14,Hello
c,10,New
~~~

### Expected JSON

~~~json
{
  "added_columns": [],
  "removed_columns": [],
  "added": [
    "c"
  ],
  "removed": [
    "b"
  ],
  "changed": {
    "a": [
      "views"
    ]
  }
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
