<!-- Source: PHP Documentation, php/doc-en, reference/io/io/poll/backend/getavailablebackends.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Io\Poll\Backend::getAvailableBackends

Returns the backends available on the platform

# Description

    array Io\Poll\Backend::getAvailableBackends()

Returns the backends an `Io\Poll\Context` can be created with on the current platform.

# Parameters

# Return Values

Returns a list of Io\Poll\Backend cases. `Io\Poll\Backend::Auto` is never part of it.

# Examples

<div id="io-poll-backend.getavailablebackends.example.basic" class="example">

<div class="title">

Io\Poll\Backend::getAvailableBackends example

</div>

```
<?php
use Io\Poll\Backend;

foreach (Backend::getAvailableBackends() as $backend) {
    echo $backend->name, PHP_EOL;
}

   
```

    Poll
    Epoll

       

</div>

# See Also

Io\Poll\Backend::isAvailable

Io\Poll\Context::\_\_construct
