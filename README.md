# SFRAME converter

This is a quick project that helps convert a sframe files to csv file.

## Motivation

Some online courses heavily leverage sframe to build models.
SFRAME's toolset is no longer being maintained or supported and has recently caused some issues building requirements to python environments.

## How To Use

Run with docker. Place sframe directories into the `/data` directory.

```
docker compose build
```

```
docker compose up
```

Converted csv files will be included in the `\data` directory.
