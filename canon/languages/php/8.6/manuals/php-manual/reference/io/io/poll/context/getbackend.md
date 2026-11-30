<!-- Source: PHP Documentation, php/doc-en, reference/io/io/poll/context/getbackend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Io\Poll\Context::getBackend

Returns the backend used by the context

# Description

    Io\Poll\Backend Io\Poll\Context::getBackend()

Returns the backend that the context polls with. This is never `Io\Poll\Backend::Auto`: a context created with it reports the backend that was selected.

# Parameters

# Return Values

Returns the Io\Poll\Backend case of the backend in use.

# Examples

<div id="io-poll-context.getbackend.example.basic" class="example">

<div class="title">

Io\Poll\Context::getBackend example

</div>

```
<?php
use Io\Poll\Backend;
use Io\Poll\Context;

$context = new Context();
var_dump($context->getBackend());

$context = new Context(Backend::Poll);
var_dump($context->getBackend());

   
```

    enum(Io\Poll\Backend::Epoll)
    enum(Io\Poll\Backend::Poll)

       

</div>

# See Also

Io\Poll\Context::\_\_construct

Io\Poll\Backend::supportsEdgeTriggering
