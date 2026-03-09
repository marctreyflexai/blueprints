#!/usr/bin/env python

import argparse
import subprocess, os

def main():
    parser = argparse.ArgumentParser(description='python wrapper script')
    parser.add_argument('-t', '--training', type=str, required=True, help='the llama factory training yaml file to use')
    parser.add_argument('-o', '--output_log', type=str, required=False, default='/output/log.txt', help='Path to save the log file with CLI arguments')
    args = parser.parse_args()

    training = args.training
    output_log = args.output_log
    my_env = os.environ.copy()
    my_env["FORCE_TORCHRUN"] = "1"
    my_env["HF_HUB_DISABLE_XET "] = "1"

    # Save all CLI arguments to the log file
    with open(output_log, 'w') as log_file:
        for arg, value in vars(args).items():
            log_file.write(f"{arg}: {value}\n")

    #subprocess.run(["/layers/flexai_pip-install/packages/bin/llamafactory-cli", "train", training ], env=my_env)


if __name__ == "__main__":
    main()
