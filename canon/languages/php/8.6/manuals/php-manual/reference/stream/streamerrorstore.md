<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamerrorstore.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The StreamErrorStore enum specifies which errors of a stream operation are stored for retrieval with `stream_last_errors`. It is the value of the [`error_store`](#context.stream.error-store) stream context option.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

StreamErrorStore

</div>

<div data-wrapper="1" role="enum">

Auto

</div>

<div data-wrapper="1" role="enum">

The stored errors depend on the error mode. This is the default.

</div>

<div data-wrapper="1" role="enum">

None

</div>

<div data-wrapper="1" role="enum">

No errors are stored.

</div>

<div data-wrapper="1" role="enum">

NonTerminating

</div>

<div data-wrapper="1" role="enum">

Only non-terminating errors are stored.

</div>

<div data-wrapper="1" role="enum">

Terminating

</div>

<div data-wrapper="1" role="enum">

Only terminating errors are stored.

</div>

<div data-wrapper="1" role="enum">

All

</div>

<div data-wrapper="1" role="enum">

All errors are stored.

</div>

# See Also

<div data-wrapper="1" role="enum">

StreamErrorMode

</div>

<div data-wrapper="1" role="enum">

stream_last_errors

</div>
