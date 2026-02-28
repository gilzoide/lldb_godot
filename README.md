# lldb_godot_cpp.py
LLDB Python script that adds custom summary for godot-cpp Variant types.


## Loading the script
To load the script, run the following command inside LLDB session:
```
command script import /path/to/lldb_godot_cpp.py
```

You can also add the command above to your `~/.lldbinit` to load it automatically in every session.

> Note for VSCode users: VSCode launch configuration with type `cppdbg` does not load `~/.lldbinit` automatically.
> Add the following to the launch configuration to ensure it gets loaded:
> ```json
> "setupCommands": [{"text": "command source ~/.lldbinit"}]
> ```
