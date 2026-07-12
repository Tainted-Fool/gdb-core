# gcore

> An exploit developer's shortcut for inspecting Linux core dumps.

## Philosophy

`gcore` exists to remove repetitive tasks from crash analysis while staying true to the Unix philosophy:

> Do one thing and do it well.

## Motivation

Instead of repeatedly typing:

```bash
gdb ./bof /tmp/core.bof.12345
```

simply run:

```bash
gcore
```

and immediately begin debugging.

## Project Status

🚧 Under development.

The project is being built incrementally, one feature at a time.

## License

MIT
