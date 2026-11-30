<!-- Source: PHP Documentation, php/doc-en, reference/svm/svmmodel/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SVMModel::\_\_construct

Construct a new SVMModel

# Description

public

SVMModel::\_\_construct

string

filename

Build a new SVMModel. Models will usually be created from the SVM::train function, but then saved models may be restored directly.

# Parameters

`filename`  
The filename for the saved model file this model should load.

# Errors/Exceptions

Throws a `SVMException` on error

# See Also

SVMModel::load
