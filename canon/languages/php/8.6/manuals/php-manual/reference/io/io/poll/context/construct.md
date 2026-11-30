<!-- Source: PHP Documentation, php/doc-en, reference/io/io/poll/context/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Io\Poll\Context::\_\_construct

Creates a polling context

# Description

<div data-wrapper="1" role="Io\\Poll\\Context">

public

</div>

<div data-wrapper="1" role="Io\\Poll\\Context">

Io\Poll\Context::\_\_construct

</div>

<div data-wrapper="1" role="Io\\Poll\\Context">

Io\Poll\Backend

</div>

<div data-wrapper="1" role="Io\\Poll\\Context">

backend

</div>

<div data-wrapper="1" role="Io\\Poll\\Context">

Io\Poll\Backend::Auto

</div>

Creates a polling context that uses the given `backend`.

# Parameters

`backend`  
The polling mechanism to use. With `Io\Poll\Backend::Auto`, the most suitable backend available on the platform is selected; Io\Poll\Context::getBackend tells which one it is.

# Errors/Exceptions

Throws an Io\Poll\BackendUnavailableException if `backend` is not available on the platform.

Throws an Io\Poll\FailedContextInitializationException if the backend cannot be initialized.

# Examples

<div id="io-poll-context.construct.example.basic" class="example">

<div class="title">

Io\Poll\Context::\_\_construct example

</div>

```
<?php
use Io\Poll\Backend;
use Io\Poll\BackendUnavailableException;
use Io\Poll\Context;

$context = new Context();
var_dump($context->getBackend());

try {
    $context = new Context(Backend::WSAPoll);
} catch (BackendUnavailableException $exception) {
    echo $exception->getMessage(), PHP_EOL;
}

   
```

    enum(Io\Poll\Backend::Epoll)
    Backend WSAPoll not available

       

</div>

# See Also

Io\Poll\Context::getBackend

Io\Poll\Backend::getAvailableBackends

Io\Poll\Backend::isAvailable
