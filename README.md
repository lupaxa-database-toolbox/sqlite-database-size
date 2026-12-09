<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">SQLite Database Size</h1>

SQLite Database Size prints a per-table size report for a SQLite database file. Each row shows the table name, an exact row count, a rough average row length, and a rough table size.

> **Note:** Table sizes are estimates. Each user table gets an equal share of on-disk file size. Average row length comes from declared column types, not stored bytes.
> Use the report for quick comparison, not capacity planning.

The PyPI name is `lupaxa-sqlite-database-size`. The import path is `lupaxa.sqlite_database_size`. The console script is `sqlite-database-size`.

## Install

```bash
pip install lupaxa-sqlite-database-size
```

Requires Python 3.11 or newer. SQLite comes with Python.

## Examples

Print the estimate for every user table:

```bash
sqlite-database-size --database ./shop.sqlite
```

Write the same report to a file:

```bash
sqlite-database-size --database ./shop.sqlite --output sizes.txt
```

A report for a file that holds two tables looks like this. Both tables show the same size because the file is split evenly:

```text
Table     | Rows | Avg Row Length | Table Size
----------+------+----------------+-----------
customers | 1200 | 11 Bytes       | 32.0 KiB
orders    | 8400 | 11 Bytes       | 32.0 KiB

Total Size: 64.0 KiB
```

Internal SQLite tables such as `sqlite_sequence` are included when they appear in `sqlite_master`.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
