<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamerrormode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The StreamErrorMode enum specifies how the errors of a stream operation are reported. It is the value of the [`error_mode`](#context.stream.error-mode) stream context option.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

StreamErrorMode

</div>

<div data-wrapper="1" role="enum">

Error

</div>

<div data-wrapper="1" role="enum">

Errors are reported as diagnostics, such as

</div>

<div data-wrapper="1" role="enum">

E_WARNING

</div>

<div data-wrapper="1" role="enum">

. This is the default.

</div>

<div data-wrapper="1" role="enum">

Exception

</div>

<div data-wrapper="1" role="enum">

A

</div>

<div data-wrapper="1" role="enum">

StreamException

</div>

<div data-wrapper="1" role="enum">

is thrown for terminating errors.

</div>

<div data-wrapper="1" role="enum">

Silent

</div>

<div data-wrapper="1" role="enum">

Errors are not reported.

</div>

# See Also

<div data-wrapper="1" role="enum">

StreamErrorStore

</div>
