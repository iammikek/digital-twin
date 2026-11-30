<!-- Source: PHP Documentation, php/doc-en, language/predefined/fiber/isrunning.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Fiber::isRunning

Determines if the fiber is running

# Description

    bool Fiber::isRunning()

# Parameters

# Return Values

Returns `true` only if the fiber is running. A fiber is considered running after a call to Fiber::start, Fiber::resume, or Fiber::throw that has not yet returned. Returns `false` if the fiber is not running.
