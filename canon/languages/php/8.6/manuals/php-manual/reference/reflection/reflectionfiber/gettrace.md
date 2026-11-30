<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfiber/gettrace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFiber::getTrace

Get the backtrace of the current execution point

# Description

    array ReflectionFiber::getTrace([int $options = DEBUG_BACKTRACE_PROVIDE_OBJECT])

Get the backtrace of the current execution point in the reflected `Fiber`.

# Parameters

`options`  
The value of `options` can be any of the following flags.

| Option | Description |
|----|----|
| `DEBUG_BACKTRACE_PROVIDE_OBJECT` | Default. |
| `DEBUG_BACKTRACE_IGNORE_ARGS` | Don't include the argument information for functions in the stack trace. |

Available options

# Return Values

The backtrace of the current execution point in the fiber.
