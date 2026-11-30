<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamerrorcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The StreamErrorCode enum identifies the kind of error that a stream operation reported. It is available as [StreamError::\$code](#streamerror.props.code).

</div>

<div data-wrapper="1" role="enum">

The same case may be reported by different wrappers for different reasons; [StreamError::\$message](#streamerror.props.message) describes the specific failure.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

StreamErrorCode

</div>

<div data-wrapper="1" role="enum">

None

</div>

<div data-wrapper="1" role="enum">

No error.

</div>

<div data-wrapper="1" role="enum">

Generic

</div>

<div data-wrapper="1" role="enum">

A generic error.

</div>

<div data-wrapper="1" role="enum">

ReadFailed

</div>

<div data-wrapper="1" role="enum">

Reading from the stream failed.

</div>

<div data-wrapper="1" role="enum">

WriteFailed

</div>

<div data-wrapper="1" role="enum">

Writing to the stream failed.

</div>

<div data-wrapper="1" role="enum">

SeekFailed

</div>

<div data-wrapper="1" role="enum">

Seeking in the stream failed.

</div>

<div data-wrapper="1" role="enum">

SeekNotSupported

</div>

<div data-wrapper="1" role="enum">

The stream does not support seeking.

</div>

<div data-wrapper="1" role="enum">

FlushFailed

</div>

<div data-wrapper="1" role="enum">

Flushing the stream failed.

</div>

<div data-wrapper="1" role="enum">

TruncateFailed

</div>

<div data-wrapper="1" role="enum">

Truncating the stream failed.

</div>

<div data-wrapper="1" role="enum">

ConnectFailed

</div>

<div data-wrapper="1" role="enum">

Connecting the socket failed.

</div>

<div data-wrapper="1" role="enum">

BindFailed

</div>

<div data-wrapper="1" role="enum">

Binding the socket to an address failed.

</div>

<div data-wrapper="1" role="enum">

ListenFailed

</div>

<div data-wrapper="1" role="enum">

Listening on the socket failed.

</div>

<div data-wrapper="1" role="enum">

AcceptFailed

</div>

<div data-wrapper="1" role="enum">

Accepting a connection on the socket failed.

</div>

<div data-wrapper="1" role="enum">

NotWritable

</div>

<div data-wrapper="1" role="enum">

The stream is not writable.

</div>

<div data-wrapper="1" role="enum">

NotReadable

</div>

<div data-wrapper="1" role="enum">

The stream is not readable.

</div>

<div data-wrapper="1" role="enum">

Disabled

</div>

<div data-wrapper="1" role="enum">

The wrapper or operation is disabled by configuration.

</div>

<div data-wrapper="1" role="enum">

NotFound

</div>

<div data-wrapper="1" role="enum">

The resource does not exist.

</div>

<div data-wrapper="1" role="enum">

PermissionDenied

</div>

<div data-wrapper="1" role="enum">

Permission was denied.

</div>

<div data-wrapper="1" role="enum">

AlreadyExists

</div>

<div data-wrapper="1" role="enum">

The file or directory already exists.

</div>

<div data-wrapper="1" role="enum">

InvalidPath

</div>

<div data-wrapper="1" role="enum">

The path is invalid.

</div>

<div data-wrapper="1" role="enum">

PathTooLong

</div>

<div data-wrapper="1" role="enum">

The path is too long.

</div>

<div data-wrapper="1" role="enum">

OpenFailed

</div>

<div data-wrapper="1" role="enum">

Opening failed.

</div>

<div data-wrapper="1" role="enum">

CreateFailed

</div>

<div data-wrapper="1" role="enum">

Creating the resource failed.

</div>

<div data-wrapper="1" role="enum">

DupFailed

</div>

<div data-wrapper="1" role="enum">

Duplicating a file descriptor failed.

</div>

<div data-wrapper="1" role="enum">

UnlinkFailed

</div>

<div data-wrapper="1" role="enum">

Deleting the file failed.

</div>

<div data-wrapper="1" role="enum">

RenameFailed

</div>

<div data-wrapper="1" role="enum">

Renaming the file or directory failed.

</div>

<div data-wrapper="1" role="enum">

MkdirFailed

</div>

<div data-wrapper="1" role="enum">

Creating the directory failed.

</div>

<div data-wrapper="1" role="enum">

RmdirFailed

</div>

<div data-wrapper="1" role="enum">

Removing the directory failed.

</div>

<div data-wrapper="1" role="enum">

StatFailed

</div>

<div data-wrapper="1" role="enum">

Retrieving file information failed.

</div>

<div data-wrapper="1" role="enum">

MetaFailed

</div>

<div data-wrapper="1" role="enum">

Changing file metadata failed.

</div>

<div data-wrapper="1" role="enum">

ChmodFailed

</div>

<div data-wrapper="1" role="enum">

Changing the file mode failed.

</div>

<div data-wrapper="1" role="enum">

ChownFailed

</div>

<div data-wrapper="1" role="enum">

Changing the file owner failed.

</div>

<div data-wrapper="1" role="enum">

CopyFailed

</div>

<div data-wrapper="1" role="enum">

Copying the file failed.

</div>

<div data-wrapper="1" role="enum">

TouchFailed

</div>

<div data-wrapper="1" role="enum">

Changing the file times failed.

</div>

<div data-wrapper="1" role="enum">

InvalidMode

</div>

<div data-wrapper="1" role="enum">

The open mode is invalid.

</div>

<div data-wrapper="1" role="enum">

InvalidMeta

</div>

<div data-wrapper="1" role="enum">

The metadata option is invalid.

</div>

<div data-wrapper="1" role="enum">

ModeNotSupported

</div>

<div data-wrapper="1" role="enum">

The open mode is not supported.

</div>

<div data-wrapper="1" role="enum">

Readonly

</div>

<div data-wrapper="1" role="enum">

The resource is read-only.

</div>

<div data-wrapper="1" role="enum">

RecursionDetected

</div>

<div data-wrapper="1" role="enum">

Infinite recursion was prevented.

</div>

<div data-wrapper="1" role="enum">

NotImplemented

</div>

<div data-wrapper="1" role="enum">

The operation is not implemented by the wrapper.

</div>

<div data-wrapper="1" role="enum">

NoOpener

</div>

<div data-wrapper="1" role="enum">

The wrapper cannot open streams.

</div>

<div data-wrapper="1" role="enum">

PersistentNotSupported

</div>

<div data-wrapper="1" role="enum">

Persistent streams are not supported.

</div>

<div data-wrapper="1" role="enum">

WrapperNotFound

</div>

<div data-wrapper="1" role="enum">

The wrapper does not exist.

</div>

<div data-wrapper="1" role="enum">

WrapperDisabled

</div>

<div data-wrapper="1" role="enum">

The wrapper is disabled.

</div>

<div data-wrapper="1" role="enum">

ProtocolUnsupported

</div>

<div data-wrapper="1" role="enum">

The protocol is not supported.

</div>

<div data-wrapper="1" role="enum">

WrapperRegistrationFailed

</div>

<div data-wrapper="1" role="enum">

Registering the wrapper failed.

</div>

<div data-wrapper="1" role="enum">

WrapperUnregistrationFailed

</div>

<div data-wrapper="1" role="enum">

Unregistering the wrapper failed.

</div>

<div data-wrapper="1" role="enum">

WrapperRestorationFailed

</div>

<div data-wrapper="1" role="enum">

Restoring the wrapper failed.

</div>

<div data-wrapper="1" role="enum">

FilterNotFound

</div>

<div data-wrapper="1" role="enum">

The stream filter does not exist.

</div>

<div data-wrapper="1" role="enum">

FilterFailed

</div>

<div data-wrapper="1" role="enum">

A stream filter failed.

</div>

<div data-wrapper="1" role="enum">

CastFailed

</div>

<div data-wrapper="1" role="enum">

Casting the stream failed.

</div>

<div data-wrapper="1" role="enum">

CastNotSupported

</div>

<div data-wrapper="1" role="enum">

The stream cannot be cast to the requested type.

</div>

<div data-wrapper="1" role="enum">

MakeSeekableFailed

</div>

<div data-wrapper="1" role="enum">

Making the stream seekable failed.

</div>

<div data-wrapper="1" role="enum">

BufferedDataLost

</div>

<div data-wrapper="1" role="enum">

Buffered data was lost during a cast.

</div>

<div data-wrapper="1" role="enum">

NetworkSendFailed

</div>

<div data-wrapper="1" role="enum">

Sending data failed.

</div>

<div data-wrapper="1" role="enum">

NetworkRecvFailed

</div>

<div data-wrapper="1" role="enum">

Receiving data failed.

</div>

<div data-wrapper="1" role="enum">

SslNotSupported

</div>

<div data-wrapper="1" role="enum">

The stream does not support encryption.

</div>

<div data-wrapper="1" role="enum">

ResumptionFailed

</div>

<div data-wrapper="1" role="enum">

Resuming failed.

</div>

<div data-wrapper="1" role="enum">

SocketPathTooLong

</div>

<div data-wrapper="1" role="enum">

The socket path is too long.

</div>

<div data-wrapper="1" role="enum">

OobNotSupported

</div>

<div data-wrapper="1" role="enum">

The stream does not support out-of-band data.

</div>

<div data-wrapper="1" role="enum">

ProtocolError

</div>

<div data-wrapper="1" role="enum">

A protocol error occurred.

</div>

<div data-wrapper="1" role="enum">

InvalidUrl

</div>

<div data-wrapper="1" role="enum">

The

</div>

<div data-wrapper="1" role="enum">

URL

</div>

<div data-wrapper="1" role="enum">

is invalid.

</div>

<div data-wrapper="1" role="enum">

InvalidResponse

</div>

<div data-wrapper="1" role="enum">

The response is invalid.

</div>

<div data-wrapper="1" role="enum">

InvalidHeader

</div>

<div data-wrapper="1" role="enum">

A header is invalid.

</div>

<div data-wrapper="1" role="enum">

InvalidParam

</div>

<div data-wrapper="1" role="enum">

A parameter or option is invalid.

</div>

<div data-wrapper="1" role="enum">

RedirectLimit

</div>

<div data-wrapper="1" role="enum">

The redirect limit was reached.

</div>

<div data-wrapper="1" role="enum">

AuthFailed

</div>

<div data-wrapper="1" role="enum">

Authentication failed.

</div>

<div data-wrapper="1" role="enum">

TimeOut

</div>

<div data-wrapper="1" role="enum">

The operation timed out.

</div>

<div data-wrapper="1" role="enum">

ArchivingFailed

</div>

<div data-wrapper="1" role="enum">

Archiving failed.

</div>

<div data-wrapper="1" role="enum">

EncodingFailed

</div>

<div data-wrapper="1" role="enum">

Encoding failed.

</div>

<div data-wrapper="1" role="enum">

DecodingFailed

</div>

<div data-wrapper="1" role="enum">

Decoding failed.

</div>

<div data-wrapper="1" role="enum">

InvalidFormat

</div>

<div data-wrapper="1" role="enum">

The data format is invalid.

</div>

<div data-wrapper="1" role="enum">

AllocationFailed

</div>

<div data-wrapper="1" role="enum">

Allocation failed.

</div>

<div data-wrapper="1" role="enum">

TemporaryFileFailed

</div>

<div data-wrapper="1" role="enum">

Creating a temporary file failed.

</div>

<div data-wrapper="1" role="enum">

LockFailed

</div>

<div data-wrapper="1" role="enum">

Locking the stream failed.

</div>

<div data-wrapper="1" role="enum">

LockNotSupported

</div>

<div data-wrapper="1" role="enum">

The stream does not support locking.

</div>

<div data-wrapper="1" role="enum">

UserspaceNotImplemented

</div>

<div data-wrapper="1" role="enum">

The user wrapper does not implement the method.

</div>

<div data-wrapper="1" role="enum">

UserspaceInvalidReturn

</div>

<div data-wrapper="1" role="enum">

A user wrapper method returned an invalid value.

</div>

<div data-wrapper="1" role="enum">

UserspaceCallFailed

</div>

<div data-wrapper="1" role="enum">

Calling a user callback failed.

</div>

# See Also

<div data-wrapper="1" role="enum">

StreamError

</div>

<div data-wrapper="1" role="enum">

stream_last_errors

</div>
