<!-- Source: PHP Documentation, php/doc-en, reference/io/io/poll/backend/isavailable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Io\Poll\Backend::isAvailable

Checks whether the backend is available on the platform

# Description

    bool Io\Poll\Backend::isAvailable()

Checks whether an `Io\Poll\Context` can be created with this backend on the current platform.

# Parameters

# Return Values

Returns `true` if the backend is available, `false` otherwise. `Io\Poll\Backend::Auto` is always available.

# Examples

<div id="io-poll-backend.isavailable.example.basic" class="example">

<div class="title">

Selecting a backend only if it is available

</div>

```
<?php
use Io\Poll\Backend;
use Io\Poll\Context;

$backend = Backend::Kqueue->isAvailable() ? Backend::Kqueue : Backend::Auto;
$context = new Context($backend);

var_dump(Backend::Auto->isAvailable());

   
```

    bool(true)

       

</div>

# See Also

Io\Poll\Backend::getAvailableBackends

Io\Poll\Context::\_\_construct
