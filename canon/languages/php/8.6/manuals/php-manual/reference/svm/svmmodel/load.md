<!-- Source: PHP Documentation, php/doc-en, reference/svm/svmmodel/load.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SVMModel::load

Load a saved SVM Model

# Description

    bool SVMModel::load(string $filename)

Load a model file ready for classification or regression.

# Parameters

`filename`  
The filename of the model.

# Return Values

Throws SVMException on error. Returns true on success.

# See Also

SVMModel::save
