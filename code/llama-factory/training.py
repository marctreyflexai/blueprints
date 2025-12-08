#!/usr/bin/env python

import argparse
import subprocess, os

def main():
    parser = argparse.ArgumentParser(description='python wrapper script')
    parser.add_argument('-t', '--training', type=str, required=True, help='the llama factory training yaml file to use')
    args = parser.parse_args()

    training = args.training
    my_env = os.environ.copy()
    my_env["FORCE_TORCHRUN"] = "1"
    my_env["HF_HUB_DISABLE_XET "] = "1"
    subprocess.run(["/layers/flexai_pip-install/packages/bin/llamafactory-cli", "train", training ], env=my_env)


if __name__ == "__main__":
    main()
