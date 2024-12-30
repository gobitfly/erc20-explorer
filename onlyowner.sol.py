
pragma solidity ^ 0.8.0;

contract AGUContract {
    address public owner = 0x97293CeAB815896883e8200AEf5a4581a70504b2;

     function sayHello() public pure returns(string memory) {
      return "Welcome to , world!";
 }

function deposit() public payable onlyOwner {
require(msg.value > 0, "Deposit amount must be greater than zero.");
balance += msg.value;
}

modifier onlyOwner(){
    require(msg.sender == owner,
            "Only the contract creator can perform this action");
}

 function withdraw(uint256 _amount) public onlyOwner {
        require(_amount <= balance, "_amount exceeds current balance");
        balance -= _amount;
  }