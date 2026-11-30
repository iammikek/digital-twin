<!-- Source: PHP Documentation, php/doc-en, language/predefined/fiber/getreturn.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Fiber::getReturn

Gets the value returned by the Fiber

# Description

    mixed Fiber::getReturn()

# Parameters

# Return Values

Returns the value returned by the `callable` provided to Fiber::\_\_construct. If the fiber has not returned a value, either because it has not been started, has not terminated, or threw an exception, a FiberError will be thrown.
