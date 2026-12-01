{
  description = "Advent of Code environment";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { self, nixpkgs }:
    let
      system = "x86_64-linux"; # change to aarch64-linux if on ARM
      pkgs = nixpkgs.legacyPackages.${system};
    in
    {
      devShells.${system}.default = pkgs.mkShell {
        # packages = [
          # (pkgs.python3.withPackages (
          #   ps: with ps; [
          #     # Add any extra libs you like for AoC (e.g., numpy, networkx, z3-solver)
          #   ]
          # ))
          # pkgs.pyright # or pkgs.basedpyright / pkgs.ruff for Neovim LSP
        # ];

        shellHook = ''
          export PYTHONPATH="$PWD:$PYTHONPATH"
        '';
      };
    };
}
