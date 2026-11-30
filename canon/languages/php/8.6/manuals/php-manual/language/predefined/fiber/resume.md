<!-- Source: PHP Documentation, php/doc-en, language/predefined/fiber/resume.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Fiber::resume

Resumes execution of the fiber with a value

# Description

    mixed Fiber::resume([mixed $value = null])

Resumes the fiber using the given value as the result of the current Fiber::suspend call.

If the fiber is not suspended when this method is called, a FiberError will be thrown.

# Parameters

`value`  
The value to resume the fiber. This value will be the return value of the current Fiber::suspend call.

# Return Values

The value provided to the next call to Fiber::suspend or `null` if the fiber returns. If the fiber throws an exception before suspending, it will be thrown from the call to this method.
